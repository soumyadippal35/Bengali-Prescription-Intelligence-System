import { Canvas,useFrame } from '@react-three/fiber'
import { Float,Sparkles } from '@react-three/drei'
import { useRef } from 'react'
import type { Group } from 'three'
function Capsule(){const ref=useRef<Group>(null);useFrame(({clock,pointer})=>{if(ref.current){ref.current.rotation.y=clock.elapsedTime*.22+pointer.x*.15;ref.current.rotation.z=.45+pointer.y*.08}});return <group ref={ref}><mesh><capsuleGeometry args={[.55,1.35,8,24]}/><meshStandardMaterial color="#20e0d1" emissive="#0eaaa9" emissiveIntensity={1.3} transparent opacity={.72}/></mesh><mesh rotation={[1.57,0,0]}><torusGeometry args={[1.12,.025,8,64]}/><meshBasicMaterial color="#79fff1"/></mesh></group>}
export default function MedicalScene(){return <Canvas camera={{position:[0,0,5.4],fov:42}} dpr={[1,1.5]}><color attach="background" args={['#07192a']}/><ambientLight intensity={.5}/><pointLight position={[3,3,5]} intensity={28} color="#75f8ed"/><pointLight position={[-3,-2,3]} intensity={15} color="#4f5bff"/><Float speed={1.5} rotationIntensity={.25} floatIntensity={.45}><Capsule/></Float><Sparkles count={38} scale={[5,5,2]} size={1.5} speed={.2} color="#8afff2"/></Canvas>}
