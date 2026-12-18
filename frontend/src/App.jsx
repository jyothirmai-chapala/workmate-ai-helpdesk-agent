import { useEffect, useRef, useState } from "react";
const API = import.meta.env.VITE_API_URL || "http://localhost:8000";
const initial = [{ role: "assistant", text: "Hi! I’m WorkMate. Ask me about leave, remote work, password resets, or IT support. You can also use the microphone." }];
export default function App() {
 const [messages,setMessages]=useState(initial),[input,setInput]=useState(""),[employeeId,setEmployeeId]=useState("E102"),[busy,setBusy]=useState(false),[voiceState,setVoiceState]=useState("idle");
 const bottom=useRef(null); useEffect(()=>bottom.current?.scrollIntoView({behavior:"smooth"}),[messages]);
 async function send(text=input,speak=false){
  const question=text.trim(); if(!question||busy)return;
  setMessages(m=>[...m,{role:"user",text:question}]);setInput("");setBusy(true);
  try{
   const response=await fetch(`${API}/chat`,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({message:question,employee_id:employeeId||null})});
   if(!response.ok)throw new Error(`Server returned ${response.status}`);
   const data=await response.json(),answer=data.answer||"No answer returned.";
   setMessages(m=>[...m,{role:"assistant",text:answer,sources:data.sources||[],blocked:data.blocked}]);
   if(speak&&"speechSynthesis"in window){const u=new SpeechSynthesisUtterance(answer);u.lang="en-IN";window.speechSynthesis.speak(u);}
  }catch(e){setMessages(m=>[...m,{role:"assistant",text:`Could not reach the helpdesk API: ${e.message}. Check that the backend is running.`}]);}
  finally{setBusy(false);}
 }
 function startVoice(){
  const Recognition=window.SpeechRecognition||window.webkitSpeechRecognition;
  if(!Recognition){setVoiceState("unsupported");return;}
  const recognition=new Recognition();recognition.lang="en-IN";recognition.interimResults=false;recognition.maxAlternatives=1;
  recognition.onstart=()=>setVoiceState("listening");recognition.onerror=()=>setVoiceState("error");recognition.onend=()=>setVoiceState("idle");
  recognition.onresult=e=>send(e.results[0][0].transcript,true);recognition.start();
 }
 return <main className="shell">
  <header className="top"><div className="brand"><div className="logo">W</div><div><h1>WorkMate <span>AI</span></h1><p>HR & IT Helpdesk Assistant</p></div></div><div className="status"><i/> Demo environment</div></header>
  <section className="hero"><div><p className="eyebrow">YOUR WORKPLACE SUPPORT, SIMPLIFIED</p><h2>How can I help you today?</h2><p>Get policy-grounded answers and employee support in one place.</p></div><div className="hero-icon">✦</div></section>
  <section className="workspace"><aside className="sidebar"><h3>Employee context</h3><label htmlFor="emp">Demo employee ID</label><input id="emp" value={employeeId} onChange={e=>setEmployeeId(e.target.value)} placeholder="e.g. E102"/><p className="hint">Synthetic demo records only. Try E102 for leave balance.</p><div className="line"/><h3>Try asking</h3>{["How many annual leave days do I get?","How do I reset my password?","What is the remote work policy?","What are IT support hours?"].map(q=><button className="suggestion" key={q} onClick={()=>send(q)}>{q}<span>↗</span></button>)}<div className="security"><span>盾</span><div><b>Security-first</b><small>Input checks · PII redaction · HR/IT scope</small></div></div></aside>
  <section className="chat"><div className="chat-head"><div><b>Helpdesk conversation</b><small>Answers grounded in internal policy documents</small></div><span className="live">● ONLINE</span></div><div className="messages">{messages.map((m,i)=><div className={`message ${m.role}`} key={i}><div className="avatar">{m.role==="assistant"?"W":"You"}</div><div className="bubble"><p>{m.text}</p>{m.sources?.length>0&&<small className="source">Sources: {m.sources.join(", ")}</small>}</div></div>)}{busy&&<div className="typing">WorkMate is thinking…</div>}<div ref={bottom}/></div>
  <div className="composer"><textarea value={input} onChange={e=>setInput(e.target.value)} onKeyDown={e=>{if(e.key==="Enter"&&!e.shiftKey){e.preventDefault();send();}}} placeholder="Ask an HR or IT question…" rows="2"/><div className="composer-actions"><span>Enter to send · Shift + Enter for new line</span><div><button className="mic" title="Speak your question" onClick={startVoice}>🎙</button><button className="send" disabled={busy||!input.trim()} onClick={()=>send()}>Send&nbsp; ↗</button></div></div>{voiceState!=="idle"&&<small className="voice">{voiceState==="listening"?"Listening… speak now":voiceState==="unsupported"?"Speech recognition is not supported in this browser. Try Chrome.":"Voice input error. Please try again."}</small>}</div></section></section>
  <footer>WorkMate AI · Synthetic demo data · Do not enter real passwords, OTPs, or sensitive personal information.</footer>
 </main>;
}
