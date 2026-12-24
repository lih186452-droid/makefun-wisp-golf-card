var m={}
while true{
let l=read_line()catch _{break}
for c in lower(l){
if c>="a"and c<="z"{
m=put(m,c,unwrap_or(get(m,c),0)+1)}}}
var ks=sort(keys(m))
var t=0
for k in ks{if m[k]>t{t=m[k]}}
while t>0{
for k in ks{if m[k]==t{print(k,t)}}
t=t-1}
