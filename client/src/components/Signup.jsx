import React, {useState} from 'react'
export default function Signup({onSignup}){
    const [username,setUsername]=useState('')
    const [password,setPassword]=useState('')
    const submit=async()=>{
        const res=await fetch('/api/signup/',{
            method:'POST',headers:{'Content-Type':'application/json'},
            body:JSON.stringify({username,password})
        })
        if(res.ok){ alert('Signup successful'); onSignup() } else { alert('Signup failed') }
    }
    return (<div style={{border:'1px solid #ddd',padding:10}}>
        <h4>Signup</h4>
        <input placeholder='username' value={username} onChange={e=>setUsername(e.target.value)} /><br/>
        <input placeholder='password' type='password' value={password} onChange={e=>setPassword(e.target.value)} /><br/>
        <button onClick={submit}>Signup</button>
    </div>)
}
