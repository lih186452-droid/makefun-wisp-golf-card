let n=parse_int(read_line()?)?
var r=[]
while true{
let l=read_line()catch _{break}
let p=split(trim(l)," ")
r=push(r,[parse_int(p[0])?,p[1]])}
for i in range(1,n+1){
var o=""
for q in r{if i%q[0]==0{o=o+q[1]}}
print(if o==""{str(i)}else{o})}
