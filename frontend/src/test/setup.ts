import '@testing-library/jest-dom/vitest'
import { afterEach } from 'vitest'
import { cleanup } from '@testing-library/react'
Object.defineProperty(URL,'createObjectURL',{value:()=> 'blob:preview',writable:true})
Object.defineProperty(URL,'revokeObjectURL',{value:()=>undefined,writable:true})
afterEach(()=>cleanup())
