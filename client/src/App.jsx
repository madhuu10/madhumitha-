import React, { useState } from 'react'
import Signup from './components/Signup'
import Login from './components/Login'
import Chat from './components/Chat'
export default function App(){
    const [token, setToken] = useState(localStorage.getItem('token') || '')
    return (<div style={{padding:20,fontFamily:'Arial'}}>
        <h2>ChatGPT RAG - Demo</h2>
        {!token ? (
            <div style={{display:'flex',gap:20}}>
                <Signup onSignup={() => {}} />
                <Login onLogin={(t)=>{ setToken(t); localStorage.setItem('token', t); }} />
            </div>
        ) : (
            <Chat token={token} onLogout={() => { setToken(''); localStorage.removeItem('token'); }} />
        )}
    </div>)
}
