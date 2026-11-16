import { render,screen } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { describe,it,expect } from 'vitest'
import App from '../App'
describe('BPIS UI',()=>{it('opens analyzer from landing page',async()=>{render(<App/>);await userEvent.click(screen.getByRole('button',{name:'Analyze now'}));expect(screen.getByRole('heading',{name:'OCR workspace'})).toBeInTheDocument()})})
