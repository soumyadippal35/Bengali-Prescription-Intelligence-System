import type { Analysis } from './types'
const base = import.meta.env.VITE_API_BASE_URL ?? ''
export async function analyze(file:File):Promise<Analysis> { const data=new FormData(); data.append('file',file); const response=await fetch(`${base}/api/analyze`,{method:'POST',body:data}); if(!response.ok){const body=await response.json().catch(()=>({detail:'Analysis request failed.'})); throw new Error(body.detail ?? 'Analysis request failed.')} return response.json() }
