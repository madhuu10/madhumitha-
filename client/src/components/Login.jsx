import React, {useState} from 'react'
export default function Login({onLogin}){
    const [username,setUsername]=useState('')
    const [password,setPassword]=useState('')
    const submit=async()=>{
        const res=await fetch('/api/token/',{
            method:'POST',headers:{'Content-Type':'application/json'},
            body:JSON.stringify({username,password})
        })
        const data=await res.json()
        if(data.access){ onLogin(data.access) } else { alert('Login failed') }
    }
    return (<div style={{border:'1px solid #ddd',padding:10}}>
        <h4>Login</h4>
        <input placeholder='username' value={username} onChange={e=>setUsername(e.target.value)} /><br/>
        <input placeholder='password' type='password' value={password} onChange={e=>setPassword(e.target.value)} /><br/>
        <button onClick={submit}>Login</button>
    </div>)
}
