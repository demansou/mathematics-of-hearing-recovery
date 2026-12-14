// Offline checks for the graph snapshot and self-contained viewer.
import { readFileSync } from 'node:fs'
import assert from 'node:assert/strict'
const load=p=>readFileSync(p,'utf8')
const s=JSON.parse(load('snapshot.json'))
assert.deepEqual(JSON.parse(load('molecular.html').match(/id="snapshot">(.*?)<\/script>/s)[1]),s)
const {records:r,roots,route,maps}=s, ids=Object.keys(r)
const [m,ch,th,c]=route
const adjacent=k=>ids.filter(j=>r[k].refs.includes(j)||r[j].refs.includes(k))
assert.equal(ids.length,301)
assert.equal(ids.reduce((n,k)=>n+r[k].refs.length,0),1220)
assert.equal(adjacent(m).length,78)
assert(r[ch].refs.includes(m)&&r[ch].refs.includes(th)&&r[c].refs.includes(th))
assert(!adjacent(m).includes(c)&&!adjacent(m).some(k=>adjacent(c).includes(k)))
assert.equal(adjacent(m).reduce((n,k)=>n+adjacent(k).filter(x=>adjacent(c).includes(x)).length,0),33)
for(const id of ids){
 const w=r[id]
 assert(w.refs.every(j=>r[j]))
 for(let i=0;i<roots.length;i++){
  assert(w.common[i].length<=w.n)
  assert(w.common[i].every(j=>r[roots[i]].refs.includes(j)))
 }
}
const score=j=>r[j].n?r[j].common[0].length**2/r[j].n:0
assert.equal(adjacent(m).sort((a,b)=>score(b)-score(a))[0],'W2940542436')
assert.equal(adjacent(m).filter(j=>r[j].refs.includes(m)).sort((a,b)=>score(b)-score(a))[0],'W4310215443')
const neighbors=m=>m.near.filter(p=>p.q<=16000000).map(p=>p.a[0])
assert.deepEqual(maps.map(m=>neighbors(m).length),[10,12,17,17])
assert.deepEqual(neighbors(maps[0]).filter(k=>maps.every(m=>neighbors(m).includes(k))),['Asn254','Met182','His251','Phe173','Ile276','Thr89'])
for(const m of maps) for(const {a,b,q} of m.near){
 assert.equal(q,[2,3,4].reduce((s,j)=>s+(a[j]-b[j])**2,0))
}
console.log('Verified snapshot, paths, highest scores, contact witnesses and embedded data.')
