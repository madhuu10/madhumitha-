import React, {useState, useEffect} from 'react'
export default function Chat({token, onLogout}){
    const [threads,setThreads]=useState([])
    const [title,setTitle]=useState('')
    const [selected,setSelected]=useState(null)
    const [message,setMessage]=useState('')
    const [messages,setMessages]=useState([])
    useEffect(()=>{ fetchThreads() },[])
    async function fetchThreads(){
        const res=await fetch('/api/threads/',{headers:{Authorization:`Bearer ${token}`}})
        const data=await res.json(); setThreads(data)
    }
    async function createThread(){
        const res=await fetch('/api/threads/',{method:'POST',headers:{'Content-Type':'application/json', Authorization:`Bearer ${token}`},body:JSON.stringify({title})})
        const t=await res.json(); setThreads([t,...threads]); setTitle('')
    }
    async function selectThread(t){
        setSelected(t); setMessages(t.messages || [])
    }
    async function sendMessage(){
        if(!selected) return alert('Select/create thread first')
        const res=await fetch(`/api/threads/${selected.id}/chat/`,{method:'POST',headers:{'Content-Type':'application/json', Authorization:`Bearer ${token}`},body:JSON.stringify({message})})
        const data=await res.json()
        setMessages(prev=>[...prev, {role:'user', content:message}, {role:'assistant', content:data.answer}]); setMessage('')
    }
    return (<div style={{display:'flex',gap:20}}>
        <div style={{width:300}}>
            <h4>Threads</h4>
            <input placeholder='new thread title' value={title} onChange={e=>setTitle(e.target.value)} /><button onClick={createThread}>Create</button>
            <ul>{threads.map(t=>(<li key={t.id}><a href='#' onClick={()=>selectThread(t)}>{t.title}</a></li>))}</ul>
            <button onClick={onLogout}>Logout</button>
        </div>
        <div style={{flex:1}}>
            <h4>Chat</h4>
            <div style={{minHeight:300,background:'#fff',padding:10}}>
                {messages.map((m,i)=>(<div key={i}><strong>{m.role}:</strong> {m.content}</div>))}
            </div>
            <textarea value={message} onChange={e=>setMessage(e.target.value)} style={{width:'100%',height:80}} />
            <button onClick={sendMessage}>Send</button>
        </div>
    </div>)
}
