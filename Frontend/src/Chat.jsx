import { useState } from "react"
import axios from "axios"
import "./Chat.css"
export default function Chat(){
    
    const[input,SetInput]=useState("");
    const[messages,SetMessages]=useState([])


    const sendMessage=async()=>{
        try{
            if(!input.trim()){
                return 
            }
            SetMessages(prev=>[...prev,{
                message:input,
                role:"user"
            }])
          const response= await axios.post("http://127.0.0.1:8000/chat",{
                message:input,
                thread_id:"123"
            })

            SetMessages(prev=>[...prev,{
                message:response.data.response,
                role:"Ai"
            }])
            SetInput("")
        }catch(error){
            console.log(error)
        }
    }

    return(
        <div className="container">
            <h1 className="header">Chatbot</h1>
            <p>What's in your mind today</p>
            {messages.map((msg,i)=>(
                <div  className="messages" key={i}>
                    <b>{msg.role}:</b>{msg.message}
                </div>
            ))}
            <div className="input-area">
            <input   value={input} onChange={(e)=>{SetInput(e.target.value)}}></input>
            <button onClick={sendMessage}>Send</button>
            </div>
        </div>
        
    )
}