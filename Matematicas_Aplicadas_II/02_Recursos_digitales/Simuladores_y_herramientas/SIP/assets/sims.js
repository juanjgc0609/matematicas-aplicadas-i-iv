(()=>{const R=String.raw,B='#5cc0ee',A='#f5b544',G='#4fd1a1',V='#bda4f5',P='#f58a9b',I='#e3e9f4',D='#8b9ab8',S={};
const rng=(id,label,min,max,step,value,fmt=v=>String(v))=>({id,label,min,max,step,value,fmt}),seg=(id,label,options,value)=>({id,label,options,value}),Q=(q,opts,right,ok)=>({parts:[{q,opts}],right,ok});
const e=(v,d=3)=>v.toExponential(d),f=(v,d=3)=>v.toFixed(d);
/* curvas de nivel */
const levels=(a,F,L,c)=>{const[x0,x1]=a.xr,[y0,y1]=a.yr,n=90,dx=(x1-x0)/n,dy=(y1-y0)/n;for(let i=0;i<n;i++)for(let j=0;j<n;j++){const q=[[0,0],[1,0],[1,1],[0,1]].map(([u,v])=>{const x=x0+(i+u)*dx,y=y0+(j+v)*dy;return[x,y,F(x,y)]});for(const l of L){const c2=[];for(let k=0;k<4;k++){const s=q[k],t=q[(k+1)%4];if((s[2]-l)*(t[2]-l)<0){const w=(l-s[2])/(t[2]-s[2]);c2.push([s[0]+w*(t[0]-s[0]),s[1]+w*(t[1]-s[1])])}}if(c2.length>1)a.line(...c2[0],...c2[1],'rgba(255,255,255,.5)',{w:1})}}};
const arrow=(a,x0,y0,x1,y1,c)=>{a.line(x0,y0,x1,y1,c,{w:3});const h=Math.atan2(y1-y0,x1-x0),s=(a.xr[1]-a.xr[0])*.025;for(const k of[2.7,-2.7])a.line(x1,y1,x1+s*Math.cos(h+k),y1+s*Math.sin(h+k),c,{w:3})};
const path=(a,t,c)=>{t.forEach((q,i)=>{if(i)a.line(t[i-1].x,t[i-1].y,q.x,q.y,c,{w:2.5});a.dot(q.x,q.y,c,3.5)})};
/* recorrido que haría el método desde la partida: se ve antes de animar */
const preview=(sim,p)=>{const t={trail:[]};for(let i=0;i<60;i++)if(sim.step(p,t,sim.calc(p,t))===false)break;return t.trail};
const ghost=(a,sim,p)=>{const t=preview(sim,p);t.forEach((q,i)=>{if(i){a.line(t[i-1].x,t[i-1].y,q.x,q.y,'#f58a9b',{w:1.3,dash:'4 4',op:.6});a.dot(q.x,q.y,'#f58a9b',2.2)}})};
const iter={init:st=>st.trail=[],edit:st=>st.trail=[],restart:st=>{st.trail=[];return{}},rewind:st=>{if(!st.trail.length)return null;st.trail=[];return{}},delay:600};

S.transformaciones={title:'Transformaciones lineales',short:'Agarra las puntas de $Ae_1$ y $Ae_2$ y deforma el plano.',eq:[R`x\mapsto Ax,\qquad A=\begin{pmatrix}a&b\\c&d\end{pmatrix}`],
controls:[...[['a',1],['b',.4],['c',.2],['d',1.2]].map(([k,v])=>rng(k,`$${k}$`,-10,10,.1,v,x=>f(x,1))),rng('t',R`De $I$ hacia $A$`,0,1,.05,1,x=>f(x,2))],
cases:[['Identidad',{a:1,b:0,c:0,d:1,t:1}],['Cizalla',{a:1,b:1,c:0,d:1,t:1}],['Invierte',{a:0,b:1,c:1,d:0,t:1}],['Colapso',{a:1,b:1,c:1,d:1,t:1}]],anim:['t',0,1,.05],
calc:p=>{const{a,b,c,d}=p,det=a*d-b*c,n=a*a+b*b+c*c+d*d,s=Math.sqrt(Math.max(0,(n+Math.sqrt(Math.max(0,n*n-4*det*det)))/2)),rank=n<=1e-20?0:Math.abs(det)<=1e-10*Math.max(1,n)?1:2;return{det,rank,smin:s?Math.abs(det)/s:0}},
views:[{tab:'Plano deformado',xlab:'$x$',ylab:'$y$',note:'La cuadrícula muestra a dónde va cada punto del plano.',legend:[[B,R`$Ae_1$`],[G,R`$Ae_2$`],[V,'rectas propias','dash']],
scene:(q,p)=>{const m=1+p.t*(p.a-1),b=p.t*p.b,c=p.t*p.c,d=1+p.t*(p.d-1),T=(x,y)=>[m*x+b*y,c*x+d*y];return{x:[-4,4],y:[-3,3],equal:true,
handles:[{x:p.a,y:p.c,c:B,drag:(x,y)=>({a:x,c:y,t:1})},{x:p.b,y:p.d,c:G,drag:(x,y)=>({b:x,d:y,t:1})}],
draw:a=>{for(let k=-6;k<=6;k++){a.line(...T(k,-6),...T(k,6),D,{op:.45});a.line(...T(-6,k),...T(6,k),D,{op:.45})}a.poly([T(0,0),T(1,0),T(1,1),T(0,1)],B,{close:true,fill:'#5cc0ee33'});
const tr=m+d,di=tr*tr-4*(m*d-b*c);if(di>=0&&(b||c||m!==d))for(const l of[(tr+Math.sqrt(di))/2,(tr-Math.sqrt(di))/2]){let u=b,v=l-m;if(Math.hypot(u,v)<1e-9){u=l-d;v=c}if(Math.hypot(u,v)<1e-9){u=+(Math.abs(l-m)<1e-9);v=1-u}const k=20/Math.hypot(u,v);a.line(-u*k,-v*k,u*k,v*k,V,{dash:'7 5'})}
arrow(a,0,0,...T(1,0),B);arrow(a,0,0,...T(0,1),G)}}}}],
values:(q,p)=>[[R`$\det M_t$`,f((1+p.t*(p.a-1))*(1+p.t*(p.d-1))-p.t*p.t*p.b*p.c,4)],[R`$\det A$`,f(q.det,4)],[R`Área $|\det A|$`,f(Math.abs(q.det),4)],['Rango',String(q.rank)],[R`$\sigma_{\min}$`,e(q.smin)]],
msg:q=>q.rank<2?R`El plano se aplastó: $\det A=0$.`:q.det<0?R`La orientación se invierte: $\det A<0$.`:R`La orientación se conserva y las áreas se multiplican por $|\det A|$.`,
notes:['Las columnas de $A$ son las imágenes de $e_1$ y $e_2$.',R`Un autovector cumple $Av=\lambda v$; si $\lambda$ no es real no hay rectas propias.`],
quiz:[Q(R`Si $\det A<0$, la transformación`,['conserva la orientación','invierte la orientación','colapsa el plano'],1,'El signo del determinante es la orientación.')]};

const ros=(x,y)=>(1-x)**2+100*(y-x*x)**2,gr=(x,y)=>[-2*(1-x)-400*x*(y-x*x),200*(y-x*x)];
const nstep=(x,y,mode)=>{const g=gr(x,y),h=2-400*y+1200*x*x,k=-400*x,det=h*200-k*k,dx=(200*g[0]-k*g[1])/det,dy=(h*g[1]-k*g[0])/det;let al=1;if(mode==='line')while(al>1/256&&ros(x-al*dx,y-al*dy)>ros(x,y))al/=2;const X=x-al*dx,Y=y-al*dy;return!Number.isFinite(X+Y)||(mode==='line'&&ros(X,Y)>ros(x,y)+1e-10)?null:{x:X,y:Y}};
S.newton_multivariable={...iter,title:'Newton en varias variables',short:'Arrastra el punto de partida a cualquier lugar y anima.',eq:[R`f(x,y)=(1-x)^2+100(y-x^2)^2`,R`x_{k+1}=x_k-\alpha H^{-1}\nabla f`],
controls:[rng('x0','$x_0$',-10,10,.05,-1.2,v=>f(v,2)),rng('y0','$y_0$',-20,100,.05,1,v=>f(v,2)),seg('mode','Regla de paso',[['full','Paso completo'],['line','Búsqueda lineal']],'full')],
cases:[['Clásico',{x0:-1.2,y0:1}],['Cerca del mínimo',{x0:1.2,y0:1.4}],['A la derecha',{x0:1.8,y0:0}]],stepName:'Una iteración',
calc:(p,st)=>{const q=st.trail?.at(-1)||{x:p.x0,y:p.y0};return{...q,v:ros(q.x,q.y),n:Math.hypot(...gr(q.x,q.y))}},
step:(p,st,d)=>{if(d.n<1e-8||st.trail.length>60)return false;const q=nstep(d.x,d.y,p.mode);if(!q)return false;if(!st.trail.length)st.trail.push({x:d.x,y:d.y});st.trail.push(q);return{}},
blocked:(p,st,d)=>!st.trail.length&&d.n<1e-8?'Ya estás en el mínimo: arrastra el punto de partida y anima.':'',
views:[{tab:'Curvas de nivel',xlab:'$x$',ylab:'$y$',note:'El mínimo está en el valle, en $(1,1)$. El paso completo puede saltar lejos y volver.',legend:[[P,'iteraciones'],[A,R`partida`,'dot'],[G,'mínimo','dot']],
scene:(d,p,st)=>({x:[-2.2,2.2],y:[-3.5,2.5],handles:[{x:p.x0,y:p.y0,c:A,drag:(x,y)=>({x0:x,y0:y})}],draw:a=>{levels(a,ros,[1,4,16,64,256,900,2500],D);if(!st.trail.length&&p.ghost==='si')ghost(a,S.newton_multivariable,p);path(a,st.trail,P);a.dot(1,1,G,6);a.dot(p.x0,p.y0,A,6);a.dot(d.x,d.y,I,5)}})},
{tab:'Error por iteración',xlab:'$k$',ylab:R`$\log_{10} f$`,note:'Cuanto más baja la línea, más cerca del mínimo.',scene:(d,p,st)=>{const lg=q=>Math.log10(Math.max(ros(q.x,q.y),1e-20)),t=st.trail.length?st.trail:[d],v=t.map(lg),g=st.trail.length?[]:preview(S.newton_multivariable,p).map(lg),all=[...v,...g];return{x:[-.3,Math.max(4,all.length&&Math.max(t.length,g.length)-1)],y:[Math.min(...all)-1,Math.max(...all)+1],draw:a=>{g.forEach((u,i)=>{if(i)a.line(i-1,g[i-1],i,u,G,{w:1.3,dash:'4 4',op:.6});a.dot(i,u,G,2.2)});v.forEach((u,i)=>{if(i)a.line(i-1,v[i-1],i,u,G,{w:2});a.dot(i,u,G,4)})}}}}],
values:(d,p,st)=>[['$k$',String(Math.max(0,st.trail.length-1))],['$(x,y)$',`(${f(d.x,4)},\\;${f(d.y,4)})`],['$f$',e(d.v)],[R`$\lVert\nabla f\rVert$`,e(d.n)]],
msg:(d,p)=>d.n<1e-6?'Llegó al mínimo.':p.mode==='line'?R`La búsqueda lineal acorta el paso hasta que $f$ no suba.`:R`Paso completo: se aplica $-H^{-1}\nabla f$ aunque $f$ suba un momento.`,
notes:['La función de Rosenbrock tiene un valle estrecho y curvo.'],quiz:[Q('En Rosenbrock, un paso completo de Newton',[R`siempre reduce $f$`,R`puede aumentar $f$`,R`no usa $H$`],1,'Lejos del punto, el modelo cuadrático falla.')]};

const fo=(x,y)=>(x-1)**2+2*(y+1)**2,pr=(x,y,c)=>{if(c==='yes'){const d=(x+y-1.5)/2;x-=d;y-=d}return{x,y}};
S.optimizacion_multivariable={...iter,title:'Optimización con y sin restricción',short:'Elige dónde empezar y mira cómo baja.',eq:[R`f(x,y)=(x-1)^2+2(y+1)^2`,R`\nabla f=\lambda\nabla g,\quad g=x+y-1.5`],
controls:[seg('method','Método',[['gd','Gradiente'],['newton','Newton']],'gd'),seg('con','Restricción',[['no','Sin restricción'],['yes','$x+y=1.5$']],'no'),rng('x0','$x_0$',-10,10,.1,-2,v=>f(v,1)),rng('y0','$y_0$',-10,10,.1,2,v=>f(v,1)),rng('rate',R`Paso $\alpha$`,.01,1,.01,.18,v=>f(v,2))],
cases:[['Paso prudente',{method:'gd',con:'no',rate:.18}],['Paso excesivo',{method:'gd',con:'no',rate:.55}],['Con restricción',{method:'gd',con:'yes',rate:.18}]],
calc:(p,st)=>{const q=st.trail?.at(-1)||pr(p.x0,p.y0,p.con),g=[2*(q.x-1),4*(q.y+1)],c=p.con==='yes';return{...q,g,c,res:c?Math.abs((g[0]-g[1])/Math.SQRT2):Math.hypot(...g)}},
step:(p,st,d)=>{if(d.res<1e-6||st.trail.length>60||Math.abs(d.x)+Math.abs(d.y)>1e6)return false;let{x,y,g}=d;if(p.method==='newton'){if(d.c){x-=(6*x-12)/6;y=1.5-x}else{x-=g[0]/2;y-=g[1]/4}}else if(d.c){const t=(g[0]-g[1])/2;x-=p.rate*t;y+=p.rate*t}else{x-=p.rate*g[0];y-=p.rate*g[1]}if(!st.trail.length)st.trail.push({x:d.x,y:d.y});st.trail.push(pr(x,y,p.con));return{}},
blocked:(p,st,d)=>!st.trail.length&&d.res<1e-6?'Ya estás en el óptimo: arrastra el punto de partida y anima.':'',
views:[{tab:'Curvas de nivel',xlab:'$x$',ylab:'$y$',note:'Cada óvalo reúne puntos de igual altura; el centro es lo más bajo.',legend:[[P,'iteraciones'],[A,'restricción'],[G,'mínimo libre','dot']],
scene:(d,p,st)=>{const s=pr(p.x0,p.y0,p.con);return{x:[-3.5,3.5],y:[-3,3],equal:true,handles:[{x:s.x,y:s.y,c:I,drag:(x,y)=>({x0:x,y0:y})}],draw:a=>{levels(a,fo,[1,2,4,7,11,16,22,30,40,60],D);if(d.c)a.fn(x=>1.5-x,A,{w:2.5});if(!st.trail.length)ghost(a,S.optimizacion_multivariable,p);path(a,st.trail,P);a.dot(1,-1,G,6);a.dot(s.x,s.y,I,5);a.dot(d.x,d.y,P,6)}}}}],
values:(d,p,st)=>[['$k$',String(Math.max(0,st.trail.length-1))],['$(x,y)$',`(${f(d.x,3)},\\;${f(d.y,3)})`],['$f$',f(fo(d.x,d.y),6)],['Residuo',f(d.res,5)],[R`$\lambda$`,d.c?f((d.g[0]+d.g[1])/2,5):'—']],
msg:d=>d.res<1e-4?(d.c?R`Óptimo sobre la recta: $\nabla f=\lambda(1,1)$.`:'Llegó al mínimo $(1,-1)$.'):d.res>1e3?R`El paso es demasiado grande y el método se aleja: baja $\alpha$.`:'Anima o avanza paso a paso.',
notes:['Sobre la recta, el residuo es la parte de $\\nabla f$ que todavía empuja a lo largo de ella.'],quiz:[Q('En un óptimo sobre $g=0$ se cumple',[R`$\nabla f=\lambda\nabla g$`,R`$\nabla f=0$ siempre`,R`$\nabla g=0$`],0,'Las dos normales son paralelas.')]};

S.gradiente_superficies={title:'Gradiente y plano tangente',short:'Mueve el punto y gira la dirección $u$.',eq:[R`f=\tfrac12x^2\pm\tfrac14y^2+0.2xy`,R`D_uf=\nabla f\cdot u`],
controls:[seg('model','Superficie',[['bowl','Cuenco'],['saddle','Silla']],'bowl'),rng('x','$x_0$',-10,10,.1,.5,v=>f(v,1)),rng('y','$y_0$',-10,10,.1,.5,v=>f(v,1)),rng('theta',R`Dirección $\theta$`,0,360,1,45,v=>v+R`^\circ`),rng('yaw','Giro de la superficie',0,360,5,45,v=>v+R`^\circ`)],
cases:[['Cuenco',{model:'bowl',x:1,y:0}],['Silla en el origen',{model:'saddle',x:0,y:0}]],anim:['theta',0,360,5],
calc:p=>{const q=p.model==='saddle'?-.25:.25,F=(x,y)=>.5*x*x+q*y*y+.2*x*y,gx=p.x+.2*p.y,gy=2*q*p.y+.2*p.x,t=p.theta*Math.PI/180,du=gx*Math.cos(t)+gy*Math.sin(t);return{F,gx,gy,t,du,n:Math.hypot(gx,gy)}},
views:[{tab:'Mapa de nivel',xlab:'$x$',ylab:'$y$',note:'Arrastra el punto blanco o la punta rosada.',legend:[[V,R`$\nabla f$`],[P,'$u$']],
scene:(d,p)=>({x:[-3,3],y:[-2.4,2.4],equal:true,handles:[{x:p.x,y:p.y,c:I,drag:(x,y)=>({x,y})},{x:p.x+Math.cos(d.t),y:p.y+Math.sin(d.t),c:P,drag:(x,y)=>({theta:(Math.round(Math.atan2(y-p.y,x-p.x)*180/Math.PI)+360)%360})}],
draw:a=>{levels(a,d.F,[-2,-1,-.5,-.2,.2,.5,1,2,3,4],D);arrow(a,p.x,p.y,p.x+d.gx,p.y+d.gy,V);arrow(a,p.x,p.y,p.x+Math.cos(d.t),p.y+Math.sin(d.t),P);a.dot(p.x,p.y,I,6)}})},
{tab:'Superficie y plano tangente',xlab:'',ylab:'',note:'El plano naranja imita a la superficie cerca del punto. Gírala con el control.',legend:[[D,'superficie'],[A,'plano tangente']],
scene:(d,p)=>{const w=p.yaw*Math.PI/180,J=(x,y,z)=>[x*Math.cos(w)-y*Math.sin(w),(x*Math.sin(w)+y*Math.cos(w))*-.4+z*.55],z0=d.F(p.x,p.y),pl=(x,y)=>z0+d.gx*(x-p.x)+d.gy*(y-p.y);return{x:[-3.4,3.4],y:[-2,3.2],equal:true,noX:true,noY:true,
draw:a=>{const mesh=(F,cx,cy,h,n,c)=>{for(let i=0;i<=n;i++){const s=-h+2*h*i/n,u=[],v=[];for(let j=0;j<=24;j++){const t=-h+2*h*j/24;u.push(J(cx+t,cy+s,F(cx+t,cy+s)));v.push(J(cx+s,cy+t,F(cx+s,cy+t)))}a.poly(u,c,{w:1});a.poly(v,c,{w:1})}};mesh(d.F,0,0,2,10,D);mesh(pl,p.x,p.y,.6,4,A);a.dot(...J(p.x,p.y,z0),I,5)}}}}],
values:d=>[['$f_x$',f(d.gx)],['$f_y$',f(d.gy)],[R`$\lVert\nabla f\rVert$`,f(d.n)],['$D_uf$',f(d.du)]],
msg:d=>d.n<1e-9?R`Punto crítico: $\nabla f=0$.`:Math.abs(d.du)<.02?R`$u$ sigue la curva de nivel: la altura no cambia.`:d.du/d.n>.995?'Esta es la subida más empinada.':R`Gira $u$ y compara $D_uf$ con $\lVert\nabla f\rVert$.`,
notes:[R`$u=(\cos\theta,\sin\theta)$ es un vector unitario.`],quiz:[Q('$D_uf$ es máxima cuando $u$',[R`es paralelo a $\nabla f$`,R`es perpendicular a $\nabla f$`,R`apunta a $-\nabla f$`],0,R`$D_uf=\lVert\nabla f\rVert\cos\alpha$.`)]};

S.integrales_dobles_regiones={title:'Fubini en una región triangular',short:'Arrastra el corte y mira cuánto aporta cada tramo.',eq:[R`\int_0^1\!\!\int_0^x f\,dy\,dx=\int_0^1\!\!\int_y^1 f\,dx\,dy`],
controls:[seg('model','Integrando',[['sum','$1+x+y$'],['product','$1+xy$']],'sum'),seg('order','Orden',[['v','$dy\\,dx$'],['h','$dx\\,dy$']],'v'),rng('s','Posición del corte',0,1,.01,.5,v=>f(v,2))],anim:['s',0,1,.02],
calc:p=>{const F=p.model==='sum'?(x,y)=>1+x+y:(x,y)=>1+x*y,N=80,d=1/N;let v=0,h=0;for(let i=0;i<N;i++){const x=(i+.5)*d,dy=x/N,dx=(1-x)/N;for(let j=0;j<N;j++){v+=F(x,(j+.5)*dy)*d*dy;h+=F(x+(j+.5)*dx,x)*d*dx}}const inner=t=>p.order==='v'?(p.model==='sum'?t+1.5*t*t:t+t**3/2):(p.model==='sum'?(1-t)*(1+t)+(1-t*t)/2:(1-t)+t*(1-t*t)/2);return{v,h,inner,exact:p.model==='sum'?1:.625}},
views:[{tab:'Región',xlab:'$x$',ylab:'$y$',note:'El segmento rosado es lo que recorre la integral de adentro.',legend:[[P,'corte']],
scene:(d,p)=>{const v=p.order==='v';return{x:[-.1,1.15],y:[-.1,1.12],equal:true,handles:[v?{x:p.s,y:0,c:P,mode:'vx',drag:x=>({s:x})}:{x:0,y:p.s,c:P,mode:'hy',drag:(x,y)=>({s:y})},{x:v?p.s:(1+p.s)/2,y:v?p.s/2:p.s,c:P,drag:(x,y)=>({s:v?x:y})}],draw:a=>{a.poly([[0,0],[1,0],[1,1]],B,{close:true,fill:'#5cc0ee22',w:2});v?a.line(p.s,0,p.s,p.s,P,{w:5}):a.line(p.s,p.s,1,p.s,P,{w:5});a.text('y=x',.62,.72,I)}}}},
{tab:'Aporte de cada corte',xlab:'posición del corte',ylab:'integral interna',note:'El área sombreada acumulada es la integral doble.',scene:(d,p)=>({x:[0,1],y:[0,2.8],handles:[{x:p.s,y:d.inner(p.s),c:P,drag:x=>({s:x})}],draw:a=>{if(p.s>0)a.area(d.inner,0,p.s,'#f58a9b33');a.fn(d.inner,P,{from:0,to:1});a.dot(p.s,d.inner(p.s),P,6)}})}],
values:(d,p)=>[['$dy\\,dx$',f(d.v,6)],['$dx\\,dy$',f(d.h,6)],['Exacto',String(d.exact)],['Corte',f(d.inner(p.s),4)]],
msg:()=>'Los dos órdenes recorren la misma región y la integral exacta es la misma. Las dos cifras son sumas numéricas, por eso difieren en los últimos decimales.',
notes:['$f$ es continua en una región cerrada y acotada, así que Fubini permite cambiar el orden.'],quiz:[Q(R`En el orden $dy\,dx$, los límites de $y$ son`,[R`$0\le y\le x$`,R`$x\le y\le 1$`,R`$0\le y\le 1$`],0,'El corte sube desde el eje hasta $y=x$.')]};
const knob=(p,x0,x1,y)=>({x:x0+p.yaw/360*(x1-x0),y,c:G,mode:'vx',drag:x=>({yaw:(x-x0)/(x1-x0)*360})});
const yawC=rng('yaw','Giro 3D',0,360,1,45,v=>v+R`^\circ`),proj=(w,k=.45)=>{w*=Math.PI/180;const h=Math.sqrt((1-k*k)/(1-.45*.45));return(x,y,z)=>[x*Math.cos(w)-y*Math.sin(w),(x*Math.sin(w)+y*Math.cos(w))*-k+z*h]};
const view3=(tab,note,draw,y=[-1.9,2.9],x=[-2.6,2.6],grab)=>({tab,xlab:'arrastra el fondo para girar',ylab:'',note,scene:(d,p,st)=>{const J=proj(p.yaw,p.tilt);return{x,y,equal:true,noX:true,noY:true,rot3:.45,handles:grab?grab(J,d,p):[],draw:a=>draw(a,J,d,p,st)}}});
/* punto de una superficie más cercano al cursor */
const nearest=(list,at,u,v)=>{let best=list[0],m=1e9;for(const q of list){const[x,y]=at(q),r=Math.hypot(x-u,y-v);if(r<m){m=r;best=q}}return best};
const mesh=Array.from({length:81*81},(_,i)=>[-2+(i%81)*.05,-2+Math.floor(i/81)*.05]);
const onSurface=(J,F,x,y,keys)=>{const q=J(x,y,F(x,y));return{x:q[0],y:q[1],c:'#e3e9f4',drag:(u,v)=>{const b=nearest(mesh,([a,c])=>J(a,c,F(a,c)),u,v);return{[keys[0]]:b[0],[keys[1]]:b[1]}}}};
S.gradiente_superficies.controls[4]=yawC;
{const v=S.gradiente_superficies.views[1],o=v.scene;v.note='El plano naranja imita a la superficie. Arrastra el punto sobre ella, o el fondo para girar.';v.scene=(d,p)=>{const w=p.yaw*Math.PI/180,k=p.tilt??.4,h=.55*Math.sqrt((1-k*k)/.84),J=(x,y,z)=>[x*Math.cos(w)-y*Math.sin(w),(x*Math.sin(w)+y*Math.cos(w))*-k+z*h],z0=d.F(p.x,p.y),pl=(x,y)=>z0+d.gx*(x-p.x)+d.gy*(y-p.y);
return{x:[-3.4,3.4],y:[-2,3.2],equal:true,noX:true,noY:true,rot3:.4,handles:[onSurface(J,d.F,p.x,p.y,['x','y'])],draw:a=>{const net=(F,cx,cy,r,n,c)=>{for(let i=0;i<=n;i++){const s=-r+2*r*i/n,u=[],v=[];for(let j=0;j<=24;j++){const t=-r+2*r*j/24;u.push(J(cx+t,cy+s,F(cx+t,cy+s)));v.push(J(cx+s,cy+t,F(cx+s,cy+t)))}a.poly(u,c,{w:1});a.poly(v,c,{w:1})}};net(d.F,0,0,2,10,D);net(pl,p.x,p.y,.6,4,A);
const q=(x,y)=>J(x,y,d.F(x,y)),s=J(p.x,p.y,z0);a.arrow(...s,...J(p.x+Math.cos(d.t)*.8,p.y+Math.sin(d.t)*.8,pl(p.x+Math.cos(d.t)*.8,p.y+Math.sin(d.t)*.8)),P,{w:2.6});a.dot(...s,I,5)}}}}

const FV={bowl:[(x,y)=>x*x+y*y,x=>2*x,[.5,1,2,3,4,6,8]],saddle:[(x,y)=>x*x-y*y,x=>2*x,[-4,-2,-1,0,1,2,4]],wave:[(x,y)=>Math.sin(x)*Math.cos(y),(x,y)=>Math.cos(x)*Math.cos(y),[-.8,-.4,0,.4,.8]]};
S.funciones_varias_variables={title:'Funciones de dos variables',short:'Una función vista como mapa, cortes y superficie.',eq:[R`z=f(x,y)`],
controls:[seg('fun','Función',[['bowl','$x^2+y^2$'],['saddle','$x^2-y^2$'],['wave',R`$\sin x\cos y$`]],'bowl'),rng('x0','$x_0$',-10,10,.1,0,v=>f(v,1)),rng('y0','$y_0$',-10,10,.1,0,v=>f(v,1)),yawC],
cases:[['Silla',{fun:'saddle',x0:1,y0:1}],['Ondulada',{fun:'wave',x0:.5,y0:.5}]],
calc:p=>{const[F,dF,L]=FV[p.fun];return{F,L,z:F(p.x0,p.y0),dx:dF(p.x0,p.y0)}},
views:[{tab:'Mapa de nivel',xlab:'$x$',ylab:'$y$',note:'Cada curva reúne puntos de igual altura. Arrastra el punto.',legend:[[P,'corte y fijo'],[V,'corte x fijo']],scene:(d,p)=>({x:[-3,3],y:[-2.4,2.4],equal:true,handles:[{x:p.x0,y:p.y0,c:I,drag:(x,y)=>({x0:x,y0:y})}],draw:a=>{levels(a,d.F,d.L,D);a.hline(p.y0,P);a.vline(p.x0,V);a.dot(p.x0,p.y0,I,6)}})},
{tab:'Cortes',xlab:'$x$ o $y$',ylab:'$z$',note:'Cada curva es la función con una variable fija.',legend:[[P,'$f(x,y_0)$'],[V,'$f(x_0,y)$']],scene:(d,p)=>({x:[-3,3],y:p.fun==='wave'?[-1.3,1.3]:p.fun==='saddle'?[-9,9]:[-1,9],handles:[{x:p.x0,y:d.z,c:P,drag:x=>({x0:x})},{x:p.y0,y:d.z,c:V,drag:y=>({y0:y})}],draw:a=>{a.fn(t=>d.F(t,p.y0),P);a.fn(t=>d.F(p.x0,t),V);a.dot(p.x0,d.z,P,6);a.dot(p.y0,d.z,V,5)}})},
view3('Superficie','Los dos cortes sobre la superficie.',(a,J,d,p)=>{const k=p.fun==='wave'?1:.25,q=(x,y)=>J(x,y,d.F(x,y)*k),line=(g,c,w)=>a.poly(Array.from({length:31},(_,i)=>g(-2+4*i/30)),c,{w});for(let i=0;i<=10;i++){const s=-2+.4*i;line(t=>q(t,s),D,1);line(t=>q(s,t),D,1)}line(t=>q(t,p.y0),P,3);line(t=>q(p.x0,t),V,3);a.dot(...q(p.x0,p.y0),I,6)},[-2.6,3.4],[-2.6,2.6],(J,d,p)=>{const k=p.fun==='wave'?1:.25;return[onSurface(J,(x,y)=>d.F(x,y)*k,p.x0,p.y0,['x0','y0'])]})],
values:(d,p)=>[['$x_0$',f(p.x0,2)],['$y_0$',f(p.y0,2)],['$z$',f(d.z)],[R`$\partial f/\partial x$`,f(d.dx)]],
msg:d=>Math.abs(d.dx)<1e-9?'Al moverte en $x$ desde aquí la altura no cambia a primer orden.':d.dx>0?'Al aumentar $x$, la altura sube.':'Al aumentar $x$, la altura baja.',
notes:['La derivada parcial en $x$ es la pendiente del corte con $y$ fija.'],quiz:[Q(R`El nivel $x^2-y^2=0$ es`,['un punto',R`las rectas $y=\pm x$`,'una circunferencia'],1,R`$x^2=y^2$.`)]};

S.jacobiano_hessiano={title:'Jacobiano, Hessiano y Taylor',short:'Compara la función con sus aproximaciones.',eq:[R`T_2=f+\nabla f\cdot d+\tfrac12 d^{\top}Hd`],
controls:[seg('model','Función',[['mixed',R`$\sin x+0.5y^2+0.2xy$`],['quad','$x^2+xy+y^2$']],'mixed'),rng('x0','$x_0$',-10,10,.05,.6,v=>f(v,2)),rng('y0','$y_0$',-10,10,.05,.4,v=>f(v,2)),rng('theta',R`Dirección $\theta$`,0,360,1,45,v=>v+R`^\circ`),rng('h','$h$',.05,2,.05,.4,v=>f(v,2))],
cases:[['Mínimo',{model:'quad',x0:0,y0:0}],['Silla',{model:'mixed',x0:1.5,y0:-.3}],['No crítico',{model:'mixed',x0:.6,y0:.4}]],anim:['h',.05,2,.05],
calc:p=>{const q=p.model==='quad',F=q?(x,y)=>x*x+x*y+y*y:(x,y)=>Math.sin(x)+.5*y*y+.2*x*y,x=p.x0,y=p.y0,gx=q?2*x+y:Math.cos(x)+.2*y,gy=q?x+2*y:y+.2*x,a=q?2:-Math.sin(x),b=q?1:.2,c=q?2:1,t=p.theta*Math.PI/180,u=Math.cos(t),v=Math.sin(t),f0=F(x,y),T1=s=>f0+s*(gx*u+gy*v),T2=s=>T1(s)+.5*s*s*(a*u*u+2*b*u*v+c*v*v),r=Math.hypot(a-c,2*b),l1=(a+c+r)/2,l2=(a+c-r)/2,g=s=>F(x+s*u,y+s*v);return{F,gx,gy,det:a*c-b*b,l1,l2,u,v,T1,T2,g,err:Math.abs(g(p.h)-T2(p.h))}},
views:[{tab:'Aproximaciones',xlab:'$h$',ylab:'valor',note:'Aleja el punto verde: $T_1$ se separa antes que $T_2$.',legend:[[I,'$f$'],[A,'$T_1$'],[G,'$T_2$']],scene:(d,p)=>{const v=[];for(let s=-2;s<=2;s+=.5)v.push(d.g(s),d.T1(s),d.T2(s));return{x:[-2,2],y:[Math.min(...v),Math.max(...v)],handles:[{x:p.h,y:d.T2(p.h),c:G,drag:x=>({h:Math.abs(x)})}],draw:a=>{a.fn(d.g,I);a.fn(d.T1,A);a.fn(d.T2,G);a.vline(p.h,D);a.dot(p.h,d.g(p.h),I,5)}}}},
{tab:'Punto y dirección',xlab:'$x$',ylab:'$y$',note:'Arrastra el punto o la punta de la dirección.',scene:(d,p)=>({x:[-3,3],y:[-2.4,2.4],equal:true,handles:[{x:p.x0,y:p.y0,c:I,drag:(x,y)=>({x0:x,y0:y})},{x:p.x0+d.u,y:p.y0+d.v,c:P,drag:(x,y)=>({theta:(Math.atan2(y-p.y0,x-p.x0)*180/Math.PI+360)%360})}],draw:a=>{levels(a,d.F,[-1,-.5,0,.25,.5,1,2,3,5,8],D);arrow(a,p.x0,p.y0,p.x0+d.u,p.y0+d.v,P);arrow(a,p.x0,p.y0,p.x0+d.gx,p.y0+d.gy,V);a.dot(p.x0,p.y0,I,6)}})}],
values:d=>[[R`$\nabla f$`,`(${f(d.gx)},\\;${f(d.gy)})`],[R`$\det H$`,f(d.det)],[R`$\lambda_1,\lambda_2$`,`${f(d.l1)},\\;${f(d.l2)}`],['$|f-T_2|$',e(d.err,2)]],
msg:d=>Math.hypot(d.gx,d.gy)>=.04?R`No es punto crítico, así que $H$ solo no clasifica.`:d.l1*d.l2<0?'Punto silla.':d.l2>0?'Mínimo local.':d.l1<0?'Máximo local.':'El criterio no decide.',
notes:[R`El Jacobiano de una función escalar es la fila $\nabla f$.`],quiz:[Q(R`Si $\nabla f=0$ y $\det H<0$, hay`,['un mínimo','un máximo','un punto silla'],2,'Autovalores de signos opuestos.')]};

const mid=(F,n)=>{const h=2/n;let s=0;for(let i=0;i<n;i++)for(let j=0;j<n;j++)s+=F(-1+(i+.5)*h,-1+(j+.5)*h)*h*h;return s};
S.integracion_multiple={title:'Integral doble por punto medio',short:'Parte el cuadrado y levanta prismas.',eq:[R`\iint_{[-1,1]^2}f\,dA\approx\sum f(x_i^*,y_j^*)\,\Delta A`],
controls:[seg('model','Integrando',[['quad','$1+x^2+y^2$'],['cusp','$1+|x|+y^2$']],'quad'),rng('n','$n$',1,60,1,6),yawC],cases:[['Grueso',{n:2}],['Fino',{n:20}]],anim:['n',1,40,1],
calc:p=>{const F=p.model==='quad'?(x,y)=>1+x*x+y*y:(x,y)=>1+Math.abs(x)+y*y,ap=mid(F,p.n),ex=p.model==='quad'?20/3:22/3;return{F,ap,ex,err:Math.abs(ap-ex)}},
views:[view3('Prismas','Cada prisma usa la altura del centro de su base.',(a,J,d,p)=>{const n=p.n,h=2/n,w=p.yaw*Math.PI/180,L=[];for(let i=0;i<n;i++)for(let j=0;j<n;j++){const x=-1+i*h,y=-1+j*h;L.push([x,y,d.F(x+h/2,y+h/2)*.55])}L.sort((q,r)=>(r[0]*Math.sin(w)+r[1]*Math.cos(w))-(q[0]*Math.sin(w)+q[1]*Math.cos(w)));for(const[x,y,z]of L){const face=(pts,c)=>a.poly(pts.map(q=>J(...q)),G,{close:true,fill:c,w:.6});face([[x,y,0],[x+h,y,0],[x+h,y,z],[x,y,z]],'#1f5d55');face([[x+h,y,0],[x+h,y+h,0],[x+h,y+h,z],[x+h,y,z]],'#2a7568');face([[x,y,z],[x+h,y,z],[x+h,y+h,z],[x,y+h,z]],'#3fae8d')}for(let i=0;i<=8;i++){const s=-1+i/4,g=(u,v)=>J(u,v,d.F(u,v)*.55);a.poly(Array.from({length:21},(_,k)=>g(-1+k/10,s)),I,{w:1,op:.6});a.poly(Array.from({length:21},(_,k)=>g(s,-1+k/10)),I,{w:1,op:.6})}},[-1.5,2.4],[-2,2],(J,d,p)=>{const top=J(p.px,p.py,d.F(p.px,p.py)*.55),k=p.tilt??.45,h=.55*Math.sqrt((1-k*k)/(1-.45*.45)),a0=p.model==='hill'?p.alt:d.F(p.px,p.py)-1;return[{x:top[0],y:top[1],c:'#e3e9f4',drag:(u,v)=>({model:'hill',alt:a0+(v-top[1])/h})}]}),
{tab:'Error',xlab:'$n$',ylab:'error',note:'Al duplicar $n$, el error cae cerca de cuatro veces.',scene:(d,p)=>({x:[0,1.8],y:[-5,0],xlog:true,ylog:true,handles:[{x:p.n,y:d.err,c:A,drag:x=>({n:x})}],draw:a=>{for(let n=1,q=mid(d.F,1);n<=60;n++){const r=mid(d.F,n+1);a.line(n,Math.abs(q-d.ex),n+1,Math.abs(r-d.ex),G,{w:2});q=r}a.dot(p.n,d.err,A,6)}})}],
values:(d,p)=>[['$S_n$',f(d.ap,6)],['$I$',f(d.ex,6)],['Error',e(d.err)],['Evaluaciones',String(p.n*p.n)]],msg:()=>'Sube $n$ y compara la suma con el valor exacto.',
notes:['La función es continua en el rectángulo, así que Fubini permite integrar en cualquier orden.'],quiz:[Q('Al duplicar $n$, las evaluaciones se multiplican por',['$2$','$4$','$8$'],1,'$(2n)^2=4n^2$.')]};

const elem=p=>{const sph=p.system==='sph',r1=p.rho,r0=Math.max(.08,r1-.12),rm=(r0+r1)/2,t0=p.theta*Math.PI/180,t1=t0+(sph?.26:.37),a=Math.max(.02,p.phi-.14),b=Math.min(Math.PI-.02,p.phi+.14),J=sph?rm*rm*Math.sin(p.phi):rm,dv=J*(r1-r0)*(t1-t0)*(sph?b-a:.2),ex=sph?(r1**3-r0**3)/3*(Math.cos(a)-Math.cos(b))*(t1-t0):(r1*r1-r0*r0)/2*(t1-t0)*.2;return{sph,r0,r1,t0,t1,a,b,J,dv,ex}};
const sector=(a,r0,r1,t0,t1)=>{const arc=(r,u,v)=>Array.from({length:13},(_,i)=>{const t=u+(v-u)*i/12;return[r*Math.cos(t),r*Math.sin(t)]});a.poly([...arc(r0,t0,t1),...arc(r1,t1,t0)],A,{close:true,fill:'#f5b54455',w:2})},circ=(a,r)=>a.poly(Array.from({length:61},(_,i)=>[r*Math.cos(i*Math.PI/30),r*Math.sin(i*Math.PI/30)]),D,{w:1});
S.integrales_triples_cambio={title:'Cambio de coordenadas y Jacobiano',short:'Arrastra el elemento y mira cómo cambia su volumen.',eq:[R`dV=r\,dr\,d\theta\,dz`,R`dV=\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta`],
controls:[seg('system','Coordenadas',[['cyl','Cilíndricas'],['sph','Esféricas']],'cyl'),rng('rho',R`$r$ o $\rho$`,.15,1,.01,.7,v=>f(v,2)),rng('theta',R`$\theta$`,0,360,1,30,v=>v+R`^\circ`),{...rng('phi',R`$\varphi$`,.15,3,.05,1,v=>f(v,2)),show:p=>p.system==='sph'},yawC],
cases:[['Cilíndricas',{system:'cyl'}],['Cerca del polo (esféricas)',{system:'sph',phi:.3}],['Ecuador (esféricas)',{system:'sph',phi:1.55}]],anim:['rho',.15,1,.05],calc:elem,
views:[{tab:'Desde arriba',xlab:'$x$',ylab:'$y$',note:'El elemento se ensancha al alejarse del eje.',scene:(d,p)=>{const k=d.sph?Math.sin(p.phi):1,m=(d.t0+d.t1)/2;return{x:[-1.4,1.4],y:[-1.15,1.15],equal:true,handles:[{x:d.r1*k*Math.cos(m),y:d.r1*k*Math.sin(m),c:A,drag:(x,y)=>({rho:Math.min(1,Math.hypot(x,y)/k),theta:((Math.atan2(y,x)-(d.t1-d.t0)/2)*180/Math.PI+360)%360})}],draw:a=>{[.25,.5,.75,1].forEach(r=>circ(a,r));sector(a,d.r0*k,d.r1*k,d.t0,d.t1)}}}},
{tab:'Corte vertical',xlab:'distancia al eje',ylab:'$z$',note:'En esféricas, arrastra para cambiar $\\varphi$ y $\\rho$.',scene:(d,p)=>{const s=(r,h)=>[r*Math.sin(h),r*Math.cos(h)],h=d.sph?s(d.r1,p.phi):[d.r1,.52];return{x:[-.3,1.6],y:[-1.15,1.15],equal:true,handles:[{x:h[0],y:h[1],c:A,drag:(x,y)=>d.sph?{rho:Math.min(1,Math.hypot(x,y)),phi:Math.atan2(Math.max(x,.01),y)}:{rho:x}}],draw:a=>{if(d.sph){a.poly(Array.from({length:61},(_,i)=>s(1,i*Math.PI/60)),D,{w:1});const q=[];for(let i=0;i<=10;i++)q.push(s(d.r1,d.a+(d.b-d.a)*i/10));for(let i=10;i>=0;i--)q.push(s(d.r0,d.a+(d.b-d.a)*i/10));a.poly(q,A,{close:true,fill:'#f5b54455'})}else{a.rect(0,0,1,1,'none',D);a.rect(d.r0,.42,d.r1,.62,'#f5b54455',A)}}}}},
view3('Región 3D','El elemento naranja dentro del sólido.',(a,J,d,p)=>{const q=(r,t,h)=>d.sph?J(r*Math.sin(h)*Math.cos(t),r*Math.sin(h)*Math.sin(t),r*Math.cos(h)):J(r*Math.cos(t),r*Math.sin(t),h),ln=(g,u,v,c,w=1)=>a.poly(Array.from({length:41},(_,i)=>g(u+(v-u)*i/40)),c,{w});for(let k=0;k<=6;k++)ln(t=>d.sph?q(1,t,k*Math.PI/6):q(1,t,k/6),0,2*Math.PI,D);for(let k=0;k<12;k++)ln(h=>q(1,k*Math.PI/6,h),0,d.sph?Math.PI:1,D);const H=d.sph?[d.a,d.b]:[.42,.62];for(const r of[d.r0,d.r1]){for(const h of H)ln(t=>q(r,t,h),d.t0,d.t1,A,2);for(const t of[d.t0,d.t1])ln(h=>q(r,t,h),...H,A,2)}for(const t of[d.t0,d.t1])for(const h of H)ln(r=>q(r,t,h),d.r0,d.r1,A,2)},[-1.7,2],[-2,2],(J,d,p)=>{const at=([r,t,h])=>d.sph?J(r*Math.sin(h)*Math.cos(t),r*Math.sin(h)*Math.sin(t),r*Math.cos(h)):J(r*Math.cos(t),r*Math.sin(t),.52),half=(d.t1-d.t0)/2,now=at([p.rho,d.t0+half,p.phi]);
return[{x:now[0],y:now[1],c:A,drag:(u,v)=>{const list=[];for(let r=.15;r<=1.001;r+=.05)for(let t=0;t<360;t+=4)for(const h of d.sph?[.2,.45,.7,.95,1.2,1.45,1.7,1.95,2.2,2.45,2.7,2.95]:[0]){const z=[r,t*Math.PI/180+half,h];list.push(z)}
const b=nearest(list,at,u,v),o={rho:b[0],theta:((b[1]-half)*180/Math.PI+360)%360};if(d.sph)o.phi=b[2];return o}}]})],
values:d=>[['$|J|$',f(d.J)],[R`$|J|\,\Delta V$`,e(d.dv)],['Volumen del bloque',e(d.ex)]],msg:d=>d.sph?R`Cerca de los polos $\sin\varphi\to0$ y el elemento se encoge.`:R`El factor de volumen es el radio. Aquí $|J|$ se toma en el radio medio del bloque, por eso es un poco menor que $r$.`,
notes:[R`El Jacobiano indica cuánto se escala un elemento pequeño.`],quiz:[Q('El Jacobiano en esféricas es',[R`$\rho$`,R`$\rho^2\sin\varphi$`,R`$\rho\sin\theta$`],1,'Dos factores radiales y uno angular.')]};

/* preguntas y notas de los originales */
const add=(id,notes,quiz)=>{S[id].notes.push(...notes);S[id].quiz.push(...quiz)};
add('transformaciones',[R`La matriz $A$ transforma cada vector $x$ en $Ax$. El signo de $\det A$ anticipa la orientación y $|\det A|$ es el factor de área.`],[Q(R`Si $\det A=0$, la transformación`,['conserva la orientación','invierte la orientación','colapsa a una dimensión menor'],2,'El plano se aplasta.')]);
add('funciones_varias_variables',['La superficie, el mapa de nivel y los cortes representan la misma función.','Los niveles positivos y negativos de la silla forman hipérbolas; el nivel cero son dos rectas que se cruzan.'],[
Q(R`En $x^2+y^2$, con $x=1$, el signo de $\partial f/\partial x$ es`,['positivo','cero','negativo'],0,R`$\partial f/\partial x=2x=2$.`),
Q(R`Los cortes de $x^2+y^2$ son`,['parábolas hacia arriba','una hacia arriba y otra hacia abajo','curvas onduladas'],0,'Ambos coeficientes son positivos.'),
Q(R`Los cortes de $x^2-y^2$ son`,['parábolas hacia arriba','una hacia arriba y otra hacia abajo','curvas onduladas'],1,R`$x^2$ es positivo y $-y^2$ negativo.`)]);
add('gradiente_superficies',[R`El plano naranja aproxima la superficie cerca del punto. La derivada direccional proyecta $\nabla f$ sobre un vector unitario, y su máximo es $\lVert\nabla f\rVert$.`],[
Q(R`Si $u$ es tangente a la curva de nivel, $D_uf$ vale`,[R`$\lVert\nabla f\rVert$`,'$0$','$1$'],1,R`A lo largo del nivel $f$ no cambia.`),
Q(R`Si $\nabla f\cdot u<0$, al avanzar según $u$ la altura`,['sube','baja','no cambia'],1,R`$D_uf=\nabla f\cdot u$.`)]);
add('jacobiano_hessiano',[R`El gradiente es el vector columna asociado al Jacobiano. $H$ reúne las segundas derivadas. $\det H$ no clasifica sin verificar antes $\nabla f=0$.`],[
Q(R`Al dividir $h$ por $2$, el error de $T_2$ se divide aproximadamente por`,['$2$','$4$','$8$'],2,'El error es de orden $h^3$.'),
Q(R`En $x^2+xy+y^2$, el origen es`,['un mínimo local','un máximo local','un punto silla'],0,R`$\nabla f=0$ y $H$ es definida positiva.`)]);
add('optimizacion_multivariable',[R`El paso controla la rapidez y puede causar oscilación. Sobre la recta, $\nabla f=\lambda(1,1)$ y la curvatura en la dirección factible es positiva: mínimo estricto.`],[Q(R`Sin restricción, el descenso diverge si`,[R`$\alpha>0.1$`,R`$\alpha>0.5$`,'nunca'],1,R`En $y$ el factor es $1-4\alpha$.`)]);
add('newton_multivariable',['La búsqueda lineal reduce el paso hasta que la función no suba.'],[Q('En una cuadrática convexa, Newton llega al mínimo en',['un paso','dos pasos','infinitos pasos'],0,'El modelo cuadrático es exacto.')]);
add('integracion_multiple',[R`$\int_{-1}^1\!\int_{-1}^1 f\,dy\,dx=\int_{-1}^1\!\int_{-1}^1 f\,dx\,dy$. La gráfica ayuda a ver el volumen; la igualdad se justifica con el teorema, no con la animación.`],[Q(R`Para $f$ suave, al duplicar $n$ el error se divide cerca de`,['$4$','$2$','$16$'],0,'Es de orden $h^2$.')]);
add('integrales_dobles_regiones',['Los límites cambian con la descripción de la misma región.'],[Q('¿Por qué ambos órdenes dan el mismo resultado?',['el integrando es continuo en una región cerrada y acotada','los límites son idénticos','la región es simétrica'],0,'Es la hipótesis de Fubini.')]);
add('integrales_triples_cambio',[R`Cilindro unitario: volumen $\pi$. Esfera unitaria: volumen $4\pi/3$.`],[Q('El Jacobiano en cilíndricas es',['$r$','$r^2$','$1$'],0,'El arco crece con el radio.'),Q('Cerca de los polos el elemento esférico',['se encoge','crece','no cambia'],0,R`$\sin\varphi\to0$.`)]);
/* colina deformable en la integral doble */
{const s=S.integracion_multiple,c0=s.calc;s.controls[0].options.push(['hill','Colina']);
s.controls.splice(2,0,rng('px','Colina en $x$',-1,1,.05,.3,v=>f(v,2)),rng('py','Colina en $y$',-1,1,.05,.2,v=>f(v,2)),rng('alt','Altura de la colina',-.9,2,.05,1,v=>f(v,2)));
s.calc=p=>{if(p.model!=='hill')return c0(p);const F=(x,y)=>1+p.alt*Math.exp(-((x-p.px)**2+(y-p.py)**2)/.15),ap=mid(F,p.n),ex=mid(F,400);return{F,ap,ex,err:Math.abs(ap-ex)}};
s.cases.push(['Colina',{model:'hill',n:12}]);
s.views.push({tab:'Deformar',xlab:'$x$',ylab:'$y$',note:'Con el integrando Colina, arrastra el centro blanco y sube o baja el punto naranja.',scene:(d,p)=>({x:[-1.6,1.6],y:[-1.2,1.2],equal:true,handles:[{x:p.px,y:p.py,c:I,drag:(x,y)=>({model:'hill',px:x,py:y})},{x:1.3,y:p.alt/2,c:A,mode:'hy',drag:(x,y)=>({model:'hill',alt:2*y})}],draw:a=>{a.rect(-1,-1,1,1,'none',D);levels(a,d.F,[.4,.7,1.1,1.4,1.7,2,2.4,2.8,3.2],G);a.vline(1.3,D);a.text('altura',1.3,1.1,I)}})})}
/* retos */
const num=v=>Math.abs(v);
window.RETOS={transformaciones:[['Área 2 con la orientación invertida',(p)=>num(p.a*p.d-p.b*p.c+2)<.11],['Aplasta el plano en una recta',p=>num(p.a*p.d-p.b*p.c)<.001]],
funciones_varias_variables:[['En la silla, halla un punto lejos del origen con pendiente en x nula',p=>p.fun==='saddle'&&p.x0===0&&num(p.y0)>.9]],
gradiente_superficies:[['Orienta u para que la altura no cambie',(p,d)=>d.n>.5&&num(d.du)<.03],['Orienta u en la subida más empinada',(p,d)=>d.n>.5&&d.du/d.n>.995]],
jacobiano_hessiano:[['Encuentra un punto donde el gradiente sea casi cero',(p,d)=>Math.hypot(d.gx,d.gy)<.08]],
optimizacion_multivariable:[['Llega al óptimo sobre la recta',(p,d)=>d.c&&d.res<.01]],newton_multivariable:[['Lleva la norma del gradiente bajo una millonésima',(p,d)=>d.n<1e-6]],
integracion_multiple:[['Logra un error menor que 0.02',(p,d)=>d.err<.02]],integrales_dobles_regiones:[['Haz un corte horizontal de longitud 0.25',p=>p.order==='h'&&num(p.s-.75)<.015]],
integrales_triples_cambio:[['Consigue un factor de volumen cercano a 0.5',(p,d)=>num(d.J-.5)<.02]]};
/* ───── superficies sólidas y volúmenes ───── */
{const R=String.raw,rad=Math.PI/180;
const RAMP=[[41,58,140],[36,112,180],[38,170,170],[118,200,112],[238,208,78],[240,138,54],[206,56,74]];
const tone=(u,light=1)=>{u=Math.max(0,Math.min(.999,u))*(RAMP.length-1);const i=Math.floor(u),t=u-i;return'rgb('+RAMP[i].map((c,j)=>Math.round(Math.min(255,(c+(RAMP[i+1][j]-c)*t)*light)))+')'};
const flat=(rgb,light=1)=>'rgb('+rgb.map(c=>Math.round(Math.min(255,c*light)))+')';
const LUZ=[.35,.55,.76];
const light=(A,B,C)=>{const u=B.map((v,i)=>v-A[i]),w=C.map((v,i)=>v-A[i]),n=[u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]],l=Math.hypot(...n)||1;if(n[2]<0)for(let i=0;i<3;i++)n[i]=-n[i];return .62+.48*Math.max(0,(n[0]*LUZ[0]+n[1]*LUZ[1]+n[2]*LUZ[2])/l)};
const cam=(yaw=35,k)=>{const c=Math.cos(yaw*rad),s=Math.sin(yaw*rad),h=Math.sqrt(1-k*k);return{c,s,h,k,J:(x,y,z)=>[y*s-x*c,-(x*s+y*c)*k+z*h],depth:(x,y,z)=>(x*s+y*c)*h+z*k,sees:n=>n[0]*s*h+n[1]*c*h+n[2]*k>0}};
/* lienzo con orden de profundidad: primero lo lejano */
const scene3=K=>{const items=[];return{
 face(pts,fill,o={}){const d=pts.reduce((t,q)=>t+K.depth(...q),0)/pts.length+(o.bias||0);items.push([d,a=>a.poly(pts.map(q=>K.J(...q)),o.edge||fill,{close:true,fill,w:o.w??.7})])},
 line(p,q,col,w=1,bias=.02){items.push([(K.depth(...p)+K.depth(...q))/2+bias,a=>a.line(...K.J(...p),...K.J(...q),col,{w})])},
 path(list,col,w,bias){for(let i=1;i<list.length;i++)this.line(list[i-1],list[i],col,w,bias)},
 paint(a){items.sort((p,q)=>p[0]-q[0]).forEach(i=>i[1](a))}}};
const lin=(a,b,n)=>Array.from({length:n+1},(_,i)=>a+(b-a)*i/n);
/* superficie z=F sobre [x0,x1]×[y0,y1]; m lleva las coordenadas del problema a las del dibujo */
const sheet=(T,F,[x0,x1,y0,y1],n,m,lo,hi,o={})=>{const X=lin(x0,x1,n),Y=lin(y0,y1,n),P=X.map(x=>Y.map(y=>[x,y,F(x,y)]));
 for(let i=0;i<n;i++)for(let j=0;j<n;j++){const q=[P[i][j],P[i+1][j],P[i+1][j+1],P[i][j+1]];if(o.keep&&!o.keep((q[0][0]+q[2][0])/2,(q[0][1]+q[2][1])/2))continue;const w=q.map(v=>m(...v)),u=(q.reduce((t,v)=>t+v[2],0)/4-lo)/(hi-lo||1),col=tone(u,light(w[0],w[1],w[3]));
  T.face(w,o.alpha?col.replace('rgb','rgba').replace(')',','+o.alpha+')'):col,{edge:o.alpha?'rgba(227,233,244,.14)':'rgba(10,16,32,.28)',w:.6})}};
const range=(F,[x0,x1,y0,y1])=>{let lo=1e99,hi=-1e99;for(const x of lin(x0,x1,30))for(const y of lin(y0,y1,30)){const z=F(x,y);if(z<lo)lo=z;if(z>hi)hi=z}return[lo,hi]};
/* piso con ejes rotulados */
const floor=(a,K,r,names=['x','y','z'],top=2.3)=>{const P=(x,y,z=0)=>K.J(x,y,z),g='rgba(139,154,184,.28)';for(const t of lin(-r,r,8)){a.line(...P(t,-r),...P(t,r),g,{w:1});a.line(...P(-r,t),...P(r,t),g,{w:1})}
 a.arrow(...P(-r,-r),...P(r*1.22,-r),'#8b9ab8',{w:1.5});a.arrow(...P(-r,-r),...P(-r,r*1.22),'#8b9ab8',{w:1.5});a.arrow(...P(-r,-r),...P(-r,-r,top),'#8b9ab8',{w:1.5});
 a.text(names[0],...P(r*1.36,-r),'#c3cde0');a.text(names[1],...P(-r,r*1.36),'#c3cde0');a.text(names[2],...P(-r,-r,top+.22),'#c3cde0')};
const view=(tab,note,draw,grab,legend,r=2,yaw0)=>({tab,note,legend,xlab:'arrastra el fondo para girar',ylab:'',scene:(d,p,st)=>{const y0=yaw0?.(p),K=cam(p.yaw??y0,p.tilt??.45);return{yaw0:y0,x:[-1.75*r,1.75*r],y:[-.66*r-.45,.66*r+2.35],equal:true,noX:true,noY:true,rot3:.45,handles:grab?grab(K,d,p):[],draw:a=>draw(a,K,d,p,st)}}});
const spot=(K,list,m,keys)=>(u,v)=>{let best,min=1e99;for(const q of list){const s=K.J(...m(q)),r=Math.hypot(s[0]-u,s[1]-v);if(r<min){min=r;best=q}}return Object.fromEntries(keys.map((k,i)=>[k,best[i]]))};
const grid=([x0,x1,y0,y1],n=80)=>lin(x0,x1,n).flatMap(x=>lin(y0,y1,n).map(y=>[x,y]));
const handle=(K,w,drag,c='#e3e9f4')=>{const s=K.J(...w);return{x:s[0],y:s[1],c,drag}};
const set=(name,tab,v)=>{const i=S[name].views.findIndex(o=>o.tab===tab);S[name].views[i]=v};

/* dos variables: la superficie y sus cortes */
{const D=[-2,2,-2,2],mapz=(F,[lo,hi])=>(x,y,z=F(x,y))=>[x,y,(z-lo)*2/(hi-lo||1)];
set('funciones_varias_variables','Superficie',view('Superficie','El color indica la altura. Arrastra el punto sobre la superficie.',(a,K,d,p)=>{const zr=range(d.F,D),m=mapz(d.F,zr),T=scene3(K);floor(a,K,2);sheet(T,d.F,D,28,m,...zr);
 T.path(lin(-2,2,60).map(t=>m(t,p.y0)),'#f58a9b',3.5,.12);T.path(lin(-2,2,60).map(t=>m(p.x0,t)),'#bda4f5',3.5,.12);T.paint(a);a.dot(...K.J(...m(p.x0,p.y0)),'#ffffffdd',5)},
 (K,d,p)=>{const m=mapz(d.F,range(d.F,D));return[handle(K,m(p.x0,p.y0),spot(K,grid(D),q=>m(...q),['x0','y0']))]},[['#f58a9b','$f(x,y_0)$'],['#bda4f5','$f(x_0,y)$']]));
set('gradiente_superficies','Superficie y plano tangente',view('Superficie y plano tangente','El parche naranja es el plano tangente; la flecha, la subida en la dirección $u$. Arrastra el punto.',(a,K,d,p)=>{const zr=range(d.F,D),m=mapz(d.F,zr),z0=d.F(p.x,p.y),pl=(x,y)=>z0+d.gx*(x-p.x)+d.gy*(y-p.y),T=scene3(K);floor(a,K,2);sheet(T,d.F,D,28,m,...zr);
 const q=[[-.85,-.85],[.85,-.85],[.85,.85],[-.85,.85]].map(([i,j])=>m(p.x+i,p.y+j,pl(p.x+i,p.y+j)));T.face(q,'rgba(245,181,68,.62)',{edge:'#ffd27d',w:2,bias:50});T.paint(a);
 const ex=p.x+Math.cos(d.t)*.8,ey=p.y+Math.sin(d.t)*.8;a.arrow(...K.J(...m(p.x,p.y,z0)),...K.J(...m(ex,ey,pl(ex,ey))),'#ff6f8a',{w:3.5,head:11});a.text('u',...K.J(...m(ex,ey,pl(ex,ey))),'#ff9aae','tag',10,-10);a.dot(...K.J(...m(p.x,p.y,z0)),'#ffffff',5)},
 (K,d,p)=>{const m=mapz(d.F,range(d.F,D));return[handle(K,m(p.x,p.y),spot(K,grid(D),q=>m(...q),['x','y']))]},[['#f5b544','plano tangente'],['#ff6f8a','dirección $u$']]))}

/* integral doble sobre el cuadrado: prismas y sólido exacto */
{const s=S.integracion_multiple,D=[-1,1,-1,1],zk=F=>2/Math.max(range(F,D)[1],.5),m=(F,k)=>(x,y,z=F(x,y))=>[1.7*x,1.7*y,z*k];
const walls=(T,K,F,mm,alpha)=>{const N=24;for(const[side,n]of[[t=>[t,-1],[0,-1,0]],[t=>[1,t],[1,0,0]],[t=>[-t,1],[0,1,0]],[t=>[-1,-t],[-1,0,0]]]){if(!K.sees(n))continue;const L=lin(-1,1,N);for(let i=0;i<N;i++){const p=side(L[i]),q=side(L[i+1]);T.face([mm(...p,0),mm(...q,0),mm(...q),mm(...p)],`rgba(56,150,180,${alpha*(n[0]?1:.78)})`,{edge:'rgba(150,215,235,.18)',w:.5,bias:.02})}}};
const peak=(K,d,p)=>{const k=zk(d.F),w=m(d.F,k)(p.px,p.py),a0=p.model==='hill'?p.alt:d.F(p.px,p.py)-1,base=K.J(...w)[1];return[handle(K,w,(u,v)=>({model:'hill',alt:a0+(v-base)/(K.h*k)}))]};
const tag=(a,K,t)=>a.text(t,-1.7,2.6,'#e3e9f4','tag');
const prisms=view('Prismas','Cada prisma usa la altura del centro de su base; juntos aproximan el volumen. Arrastra el punto para levantar una colina.',(a,K,d,p)=>{const k=zk(d.F),mm=m(d.F,k),n=p.n,h=2/n;floor(a,K,1.9,['x','y','f']);const list=[];for(let i=0;i<n;i++)for(let j=0;j<n;j++)list.push([-1+i*h,-1+j*h]);list.sort((q,r)=>K.depth(1.7*(q[0]+h/2),1.7*(q[1]+h/2),0)-K.depth(1.7*(r[0]+h/2),1.7*(r[1]+h/2),0));
 const top=range(d.F,D)[1],edge=n>30?'rgba(10,16,32,.25)':'rgba(10,16,32,.55)';
 for(const[x,y]of list){const z=d.F(x+h/2,y+h/2),c=[[x,y],[x+h,y],[x+h,y+h],[x,y+h]],u=z/top,poly=(pts,fill)=>a.poly(pts.map(q=>K.J(...q)),edge,{close:true,fill,w:.6});
  [[0,1,[0,-1,0],.72],[1,2,[1,0,0],.56],[2,3,[0,1,0],.72],[3,0,[-1,0,0],.56]].forEach(([i0,i1,nn,l])=>{if(K.sees(nn))poly([mm(...c[i0],0),mm(...c[i1],0),mm(...c[i1],z),mm(...c[i0],z)],tone(u,l))});
  poly(c.map(q=>mm(...q,z)),tone(u,1.08))}
 const T=scene3(K);sheet(T,d.F,D,14,mm,0,top,{alpha:.16});T.paint(a);tag(a,K,`S_{${n}}=${d.ap.toFixed(4)}`)},peak,null,1.9);
const exact=view('Volumen exacto','Este es el sólido bajo la superficie: su volumen es la integral. Arrastra el punto para levantar una colina.',(a,K,d,p)=>{const k=zk(d.F),mm=m(d.F,k),T=scene3(K),top=range(d.F,D)[1];floor(a,K,1.9,['x','y','f']);walls(T,K,d.F,mm,.55);sheet(T,d.F,D,28,mm,0,top);T.paint(a);tag(a,K,`V=\\iint f\\,dA=${d.ex.toFixed(4)}`)},peak,null,1.9);
s.views[0]=prisms;s.views.splice(1,0,exact)}

/* región triangular: el volumen que se va acumulando */
{const s=S.integrales_dobles_regiones,M=(x,y,z)=>[3.4*x-1.7,3.4*y-1.7,z*.78];
const vol=view('Volumen','La parte sólida es el volumen acumulado hasta el corte; el corte rosado es la integral de adentro. Arrastra el punto.',(a,K,d,p)=>{const F=p.model==='sum'?(x,y)=>1+x+y:(x,y)=>1+x*y,v=p.order==='v',c=p.s,T=scene3(K),done=(x,y)=>(v?x:y)<=c+1e-9;floor(a,K,1.7,['x','y','f'],2.3);
 a.poly([[0,0],[1,0],[1,1]].map(q=>K.J(...M(...q,0))),'#5cc0ee',{close:true,fill:'rgba(92,192,238,.25)',w:2});
 const N=28,H=1/N,cell=(solid)=>{for(let i=0;i<N;i++)for(let j=0;j<N;j++){const x=i*H,y=j*H;if(y>x+1e-9)continue;const t=v?x:y,a0=solid?t:Math.max(t,c),a1=solid?Math.min(t+H,c):t+H;if(a1-a0<1e-9)continue;
   const xs=v?[a0,a1]:[x,x+H],ys=v?[y,y+H]:[a0,a1],q=[[xs[0],ys[0]],[xs[1],ys[0]],[xs[1],ys[1]],[xs[0],ys[1]]].map(([X,Y])=>[X,Math.min(Y,X)]),w=q.map(([X,Y])=>M(X,Y,F(X,Y))),col=tone((F(x,y)-1)/2,light(w[0],w[1],w[2]===w[1]?w[3]:w[2]));
   T.face(w,solid?col:'rgba(139,154,184,.10)',{edge:solid?'rgba(10,16,32,.28)':'rgba(195,205,224,.28)',w:.6})}};cell(true);cell(false);
 const wall=(p0,p1,n,fill,edge,bias=0)=>{const L=lin(0,1,20),at=t=>[p0[0]+(p1[0]-p0[0])*t,p0[1]+(p1[1]-p0[1])*t];if(n&&!K.sees(n))return;for(let i=0;i<20;i++){const q=at(L[i]),r=at(L[i+1]);T.face([M(...q,0),M(...r,0),M(...r,F(...r)),M(...q,F(...q))],fill,{edge,w:.5,bias})}};
 const blue='rgba(56,150,180,.62)',be='rgba(150,215,235,.2)';
 if(c>0){if(v){wall([0,0],[c,0],[0,-1,0],blue,be);wall([0,0],[c,c],[-1,1,0],blue,be)}else{wall([c,c],[0,0],[-1,1,0],blue,be);wall([1,0],[1,c],[1,0,0],blue,be);wall([0,0],[1,0],[0,-1,0],blue,be)}}
 const a0=v?[c,0]:[c,c],a1=v?[c,c]:[1,c];if(Math.hypot(a1[0]-a0[0],a1[1]-a0[1])>1e-6){wall(a0,a1,null,'rgba(245,138,155,.9)','rgba(245,138,155,.9)',.05);T.path(lin(0,1,20).map(t=>{const x=a0[0]+(a1[0]-a0[0])*t,y=a0[1]+(a1[1]-a0[1])*t;return M(x,y,F(x,y))}),'#ffd0d8',3,.2)}
 T.paint(a);let acc=0;for(let i=0;i<200;i++)acc+=d.inner((i+.5)*c/200)*c/200;a.text(`V(${c.toFixed(2)})=${acc.toFixed(4)}`,0,3.05,'#e3e9f4','tag')},
 (K,d,p)=>{const v=p.order==='v',w=v?M(p.s,0,0):M(1,p.s,0);return[handle(K,w,(u,q)=>spot(K,lin(0,1,200).map(t=>[t]),([t])=>v?M(t,0,0):M(1,t,0),['s'])(u,q),'#f58a9b')]},[['#f58a9b','corte']],1.7,p=>p.order==='v'?155:68);
s.views.unshift(vol)}

/* coordenadas: el sólido y su elemento de volumen */
set('integrales_triples_cambio','Región 3D',view('Región 3D','El bloque blanco es el elemento $dV$ dentro del sólido. Arrástralo.',(a,K,d,p)=>{const k=d.sph?1.45:1.7,W=(r,t,h)=>d.sph?[k*r*Math.sin(h)*Math.cos(t),k*r*Math.sin(h)*Math.sin(t),k*r*Math.cos(h)+k]:[k*r*Math.cos(t),k*r*Math.sin(t),h*k],T=scene3(K);
 floor(a,K,1.9,['x','y','z'],d.sph?3.15:2.3);const shell=(f,nu,nv,u1,v1)=>{for(let i=0;i<nu;i++)for(let j=0;j<nv;j++){const q=[[i,j],[i+1,j],[i+1,j+1],[i,j+1]].map(([u,v])=>f(u*u1/nu,v*v1/nv)),c=f((i+.5)*u1/nu,(j+.5)*v1/nv),n=d.sph?[c[0],c[1],c[2]-k]:[c[0],c[1],0],l=Math.hypot(...n)||1,sh=.6+.5*Math.max(0,(n[0]*LUZ[0]+n[1]*LUZ[1]+n[2]*LUZ[2])/l);T.face(q,tone(c[2]/(d.sph?2*k:k),sh).replace('rgb','rgba').replace(')',K.sees(n)?',.34)':',.72)'),{edge:'rgba(255,255,255,.2)',w:.5})}};
 if(d.sph)shell((t,h)=>W(1,t,h),24,12,2*Math.PI,Math.PI);else{shell((t,h)=>W(1,t,h),28,4,2*Math.PI,1);shell((t,r)=>W(r,t,0),28,3,2*Math.PI,1);shell((t,r)=>W(r,t,1),28,3,2*Math.PI,1);for(let i=0;i<28;i++){const t=i*Math.PI/14,u=(i+1)*Math.PI/14;T.line(W(1,t,1),W(1,u,1),'#ffd9a8',2)}}
 const H=d.sph?[d.a,d.b]:[.42,.62],R_=[d.r0,d.r1],A_=[d.t0,d.t1],quad=(f,l)=>{const q=[[0,0],[1,0],[1,1],[0,1]].map(([i,j])=>f(i,j));T.face(q,flat([240,244,255],Math.min(1,l)),{edge:'#0a0f1c',w:1.6,bias:50})};
 const C=W((d.r0+d.r1)/2,(d.t0+d.t1)/2,(H[0]+H[1])/2),faces=[[(i,j)=>W(R_[1],A_[i],H[j]),1],[(i,j)=>W(R_[0],A_[i],H[j]),.6],[(i,j)=>W(R_[i],A_[0],H[j]),.75],[(i,j)=>W(R_[i],A_[1],H[j]),.85],[(i,j)=>W(R_[i],A_[j],H[0]),d.sph?1.12:.55],[(i,j)=>W(R_[i],A_[j],H[1]),d.sph?.7:1.12]];
 faces.forEach(([f,l])=>{const c=[[0,0],[1,0],[1,1],[0,1]].map(([i,j])=>f(i,j)).reduce((t,v)=>t.map((x,i)=>x+v[i]/4),[0,0,0]),n=c.map((v,i)=>v-C[i]);if(K.sees(n))quad(f,l)});T.paint(a)},
 (K,d,p)=>{const k=d.sph?1.45:1.7,half=(d.t1-d.t0)/2,at=([r,t,h])=>d.sph?[k*r*Math.sin(h)*Math.cos(t),k*r*Math.sin(h)*Math.sin(t),k*r*Math.cos(h)+k]:[k*r*Math.cos(t),k*r*Math.sin(t),.52*k];
 return[handle(K,at([p.rho,d.t0+half,p.phi]),(u,v)=>{const list=[];for(let r=.15;r<=1.001;r+=.05)for(let t=0;t<360;t+=4)for(const h of d.sph?[.2,.45,.7,.95,1.2,1.45,1.7,1.95,2.2,2.45,2.7,2.95]:[0])list.push([r,t*rad+half,h]);const b=spot(K,list,at,['r','t','h'])(u,v),o={rho:b.r,theta:((b.t-half)/rad+360)%360};if(d.sph)o.phi=b.h;return o},'#ffffff')]},null,1.9))}
/* ───── mapas de calor ───── */
{const R=String.raw,soft='rgba(255,255,255,.45)';
const under=(name,tab,paint)=>{const v=S[name].views.find(v=>v.tab===tab);if(!v)throw new Error(name+' '+tab);const sc0=v.scene;v.scene=(d,p,st)=>{const sc=sc0.call(v,d,p,st),dr=sc.draw;sc.draw=a=>{paint(a,d,p);dr.call(sc,a)};return sc}};
under('funciones_varias_variables','Mapa de nivel',(a,d)=>a.heat(d.F,{name:'$f$'}));
under('gradiente_superficies','Mapa de nivel',(a,d)=>a.heat(d.F,{name:'$f$'}));
under('jacobiano_hessiano','Punto y dirección',(a,d)=>a.heat(d.F,{name:'$f$'}));
under('newton_multivariable','Curvas de nivel',a=>a.heat((x,y)=>(1-x)**2+100*(y-x*x)**2,{scale:'log',name:'$f$'}));
under('optimizacion_multivariable','Curvas de nivel',a=>a.heat((x,y)=>(x-1)**2+2*(y+1)**2,{scale:'sqrt',name:'$f$'}));
under('integracion_multiple','Deformar',(a,d)=>a.heat(d.F,{name:'$f$'}));
under('integrales_dobles_regiones','Región',(a,d,p)=>a.heat((x,y)=>y<=x&&x<=1&&y>=0?(p.model==='sum'?1+x+y:1+x*y):NaN,{name:'$f$',lo:1,hi:p.model==='sum'?3:2,op:.85}));
under('integrales_triples_cambio','Desde arriba',(a,d,p)=>{const k=d.sph?Math.max(Math.sin(p.phi),.02):1;a.heat((x,y)=>{const r=Math.hypot(x,y);return r<=k?(d.sph?(r/k)**2*k:r):NaN},{name:'$|J|$',lo:0,hi:1,op:.8})});
under('integrales_triples_cambio','Corte vertical',(a,d)=>a.heat((x,z)=>d.sph?(x>=0&&x*x+z*z<=1?x*Math.hypot(x,z):NaN):(x>=0&&x<=1&&z>=0&&z<=1?x:NaN),{name:'$|J|$',lo:0,hi:1,op:.8}));
}
/* ───── manipulación en error e histograma ───── */
{const R=String.raw;const hook=(name,tab,fn,note)=>{const v=S[name].views.find(v=>v.tab===tab);const sc0=v.scene;v.scene=(d,p,st)=>{const sc=sc0.call(v,d,p,st);fn(sc,d,p,st);return sc};if(note)v.note=note};
hook('newton_multivariable','Error por iteración',(sc,d,p,st)=>{const n=st.trail.length?st.trail.length-1:0,y=Math.log10(Math.max((1-d.x)**2+100*(d.y-d.x*d.x)**2,1e-20)),dr=sc.draw;
 sc.draw=a=>{a.vline(n,'#f5b544');dr.call(sc,a)};
 sc.handles=[{mode:'vx',x:n,y,c:'#f5b544',drag:u=>{const t={trail:[]},sim=S.newton_multivariable;for(let i=0;i<60;i++)if(sim.step(p,t,sim.calc(p,t))===false)break;const k=Math.max(0,Math.min(t.trail.length-1,Math.round(u)));st.trail=k?t.trail.slice(0,k+1):[]}}]},'Arrastra la línea vertical para avanzar o devolver iteraciones.');
}
/* ───── sistemas con estructura: la aleta de enfriamiento ───── */
{const R=String.raw,TOL=1e-6,KMAX=20000;
const aleta=n=>{const L=.1,m=10,h=L/n;return{n,h,dl:2+(m*h)**2,tb:80,L,m}};
const thomasA=s=>{const{n,dl,tb}=s,c=new Float64Array(n),g=new Float64Array(n),x=new Float64Array(n);c[0]=-1/dl;g[0]=tb/dl;
 for(let i=1;i<n;i++){const sub=i===n-1?-2:-1,den=dl-sub*c[i-1];c[i]=i<n-1?-1/den:0;g[i]=-sub*g[i-1]/den}
 x[n-1]=g[n-1];for(let i=n-2;i>=0;i--)x[i]=g[i]-c[i]*x[i+1];return x};
const resid=(s,x)=>{const{n,dl,tb}=s;let q=0;for(let i=0;i<n;i++){const l=i?x[i-1]:0,r=i<n-1?x[i+1]:0,ax=i===n-1?dl*x[i]-2*x[i-1]:dl*x[i]-l-r,di=i?0:tb;q+=(di-ax)**2}return Math.sqrt(q)/tb};
const paso=(s,x,gs)=>{const{n,dl,tb}=s,y=gs?x:new Float64Array(x);for(let i=0;i<n;i++){const l=i?(gs?y[i-1]:x[i-1]):0,r=i<n-1?x[i+1]:0;y[i]=i===n-1?2*(gs?y[i-1]:x[i-1])/dl:((i?0:tb)+l+r)/dl}return y};
const historia=(s,gs,K)=>{let x=new Float64Array(s.n);const h=[resid(s,x)];let hit=-1;for(let k=1;k<=K;k++){x=paso(s,x,gs);const r=resid(s,x);h.push(r);if(hit<0&&r<TOL)hit=k}return{h,hit,x}};
const iterar=(s,gs,k)=>{let x=new Float64Array(s.n);for(let i=0;i<k;i++)x=paso(s,x,gs);return x};
const NM={jac:'Jacobi',gs:'Gauss–Seidel',dir:'Thomas (directo)'},CM={jac:A,gs:V,dir:G};
S.sistemas_iterativos={title:'Sistemas tridiagonales y métodos iterativos',short:'La aleta de enfriamiento resuelta con eliminación y con iteraciones.',
eq:[R`-\theta_{i-1}+\big(2+m^2h^2\big)\theta_i-\theta_{i+1}=0`,R`\rho_J=\dfrac{2\cos\frac{\pi}{2n}}{2+m^2h^2},\qquad\rho_{GS}=\rho_J^2`],
controls:[rng('n','Tramos $n$',2,80,1,10),seg('method','Método',[['jac','Jacobi'],['gs','Gauss–Seidel'],['dir','Thomas']],'jac'),rng('k','Iteraciones $k$',0,KMAX,1,50)],
cases:[['Malla gruesa',{n:10,method:'jac',k:50}],['Gauss–Seidel',{n:10,method:'gs',k:50}],['Malla fina',{n:40,method:'jac',k:2000}],['Directo',{n:40,method:'dir'}]],anim:['k',0,3000,25],
calc:p=>{const s=aleta(p.n),th=thomasA(s),rJ=2*Math.cos(Math.PI/(2*p.n))/s.dl,rG=rJ*rJ,pJ=Math.ceil(Math.log(TOL)/Math.log(rJ)),pG=Math.ceil(Math.log(TOL)/Math.log(rG)),
 K=Math.min(KMAX,Math.max(p.k,Math.ceil(1.15*pJ),20)),HJ=historia(s,false,K),HG=historia(s,true,Math.min(K,Math.max(p.k,Math.ceil(1.3*pG),20))),
 it=p.method==='dir'?th:iterar(s,p.method==='gs',p.k);let err=0;for(let i=0;i<p.n;i++)err=Math.max(err,Math.abs(it[i]-th[i]));
 const ex=x=>s.tb*Math.cosh(s.m*(s.L-x))/Math.cosh(s.m*s.L);let disc=0;for(let i=0;i<p.n;i++)disc=Math.max(disc,Math.abs(th[i]-ex((i+1)*s.h)));
 return{s,th,it,err,disc,rJ,rG,pJ,pG,HJ,HG,K,ex,res:p.method==='dir'?resid(s,th):resid(s,it)}},
views:[{tab:'Perfil de temperatura',xlab:'distancia a la base (cm)',ylab:R`$\theta$ (K)`,note:'La curva clara es la solución exacta; los puntos verdes, la solución del sistema con Thomas; los de color, el iterado actual.',
 legend:[[I,'exacta'],[G,'Thomas','dot'],[A,'iterado','dot']],
 scene:(d,p)=>({x:[-.3,10.3],y:[-4,86],draw:a=>{a.fn(x=>d.ex(x/100),I,{from:0,to:10,w:1.4});const xs=i=>100*(i+1)*d.s.h;
  for(let i=0;i<p.n;i++)a.dot(xs(i),d.th[i],G,p.n>40?2.5:3.5);
  if(p.method!=='dir'){const c=CM[p.method];for(let i=0;i<p.n;i++){if(i)a.line(xs(i-1),d.it[i-1],xs(i),d.it[i],c,{w:1.8});a.dot(xs(i),d.it[i],c,p.n>40?2.5:4)}}
  a.dot(0,80,I,5)}})},
 {tab:'Convergencia',xlab:'iteración $k$',ylab:'residuo relativo',note:'Cada método reduce el residuo por un factor cercano a su radio espectral en cada iteración. La línea punteada es la tolerancia $10^{-6}$.',
 legend:[[A,'Jacobi'],[V,'Gauss–Seidel']],
 scene:(d,p)=>{const X=Math.max(d.K,p.k,10);return{x:[0,X*1.02],y:[-8.5,.5],ylog:true,handles:[{mode:'vx',x:p.k,y:1e-8,c:I,drag:u=>({k:Math.max(0,Math.round(u))})}],draw:a=>{a.hline(TOL,D);
  for(const[H,c]of[[d.HJ.h,A],[d.HG.h,V]]){const st=Math.max(1,Math.floor(H.length/500)),L=[];for(let k=0;k<H.length;k+=st)L.push([k,Math.max(H[k],1e-9)]);a.poly(L,c,{w:2.2})}
  a.vline(p.k,I)}}}},
 {tab:'Costo',table:(d,p)=>{const n=p.n,obs=(H,P)=>H.hit>0?String(H.hit):'más de '+(H.h.length-1);return[['Método','Operaciones por paso','Pasos hasta $10^{-6}$','Operaciones totales'],
  [['Thomas (directo)','—','—',String(8*n)],['Jacobi',String(5*n),obs(d.HJ),String(5*n*(d.HJ.hit>0?d.HJ.hit:d.pJ))],['Gauss–Seidel',String(5*n),obs(d.HG),String(5*n*(d.HG.hit>0?d.HG.hit:d.pG))],
  ['Eliminación densa','—','—',String(Math.round(2*n**3/3))]]]}}],
values:(d,p)=>[[R`$\rho_J$`,f(d.rJ,6)],[R`$\rho_{GS}$`,f(d.rG,6)],['Pasos previstos (Jacobi, GS)',d.pJ+' y '+d.pG],[p.method==='dir'?'Residuo de Thomas':'Diferencia con Thomas',p.method==='dir'?e(d.res,1):e(d.err,2)+' K'],['Error de discretización',e(d.disc,2)+' K']],
msg:(d,p)=>p.method==='dir'?R`Thomas resuelve el sistema en unas $${8*p.n}$ operaciones, sin iterar. El error frente a la solución exacta de la ecuación, $${e(d.disc,1)}$ K, es el de la discretización y baja como $h^2$.`:
 d.res<TOL?`${NM[p.method]} ya alcanzó la tolerancia. Duplique $n$ y observe cuántas iteraciones más necesita.`:`Con $k=${p.k}$ el residuo es ${e(d.res,2)}. ${NM[p.method]} necesita del orden de ${p.method==='gs'?d.pG:d.pJ} iteraciones para llegar a $10^{-6}$.`,
notes:[R`La matriz de la aleta es estrictamente diagonal dominante, por lo que Jacobi y Gauss–Seidel convergen y la eliminación no necesita pivoteo. Al refinar la malla, $\rho_J$ se acerca a $1$ como $1-\frac{\pi^2}{8n^2}$, y el número de iteraciones crece como $n^2$.`,
 R`Para matrices tridiagonales con este patrón de signos, $\rho_{GS}=\rho_J^2$: un paso de Gauss–Seidel vale por dos de Jacobi.`],
quiz:[Q('Al duplicar el número de tramos, las iteraciones de Jacobi necesarias se multiplican aproximadamente por',['$2$','$4$','$8$'],1,R`$-\ln\rho_J\approx\frac{\pi^2}{8n^2}$, así que el número de pasos crece como $n^2$.`),
 Q('¿Qué método conviene para la aleta con 80 tramos?',['Thomas','Jacobi','Gauss–Seidel'],0,'El directo cuesta del orden de $8n$ operaciones; los iterativos, miles de pasos.')]};
}

/* ───── superficies parametrizadas y cubatura ───── */
{const R=String.raw,ff=1.2,aa=1.5;
const gl=n=>{const x=[],w=[];for(let i=1;i<=n;i++){let z=Math.cos(Math.PI*(i-.25)/(n+.5)),dp=0;for(let it=0;it<100;it++){let p0=1,p1=z;for(let k=2;k<=n;k++){const p2=((2*k-1)*z*p1-(k-1)*p0)/k;p0=p1;p1=p2}dp=n*(z*p1-p0)/(z*z-1);const dz=p1/dp;z-=dz;if(Math.abs(dz)<1e-15)break}x.push(z);w.push(2/((1-z*z)*dp*dp))}return{x,w}};
const SF={esfera:{D:[0,Math.PI,0,2*Math.PI],r:(u,v)=>[Math.sin(u)*Math.cos(v),Math.sin(u)*Math.sin(v),Math.cos(u)],dS:(u,v)=>Math.sin(u),ex:4*Math.PI,lab:[R`$\varphi$`,R`$\theta$`],k:1,txt:R`r=(\sin\varphi\cos\theta,\ \sin\varphi\sin\theta,\ \cos\varphi)`},
 antena:{D:[0,aa,0,2*Math.PI],r:(u,v)=>[u*Math.cos(v),u*Math.sin(v),u*u/(4*ff)],dS:(u,v)=>u*Math.sqrt(1+u*u/(4*ff*ff)),ex:8*Math.PI*ff*ff/3*((1+aa*aa/(4*ff*ff))**1.5-1),lab:[R`$\rho$`,R`$\theta$`],k:1/1.5,txt:R`r=(\rho\cos\theta,\ \rho\sin\theta,\ \rho^2/4f)`},
 silla:{D:[-10,10,-10,10],r:(u,v)=>[u,v,u*v/20],dS:(u,v)=>Math.sqrt(1+(u*u+v*v)/400),ex:null,lab:['$x$','$y$'],k:.1,txt:R`z=\dfrac{xy}{20}`}};
const regla=(F,D,m,n)=>{const[a,b,c,d]=D;if(m==='gauss'){const{x,w}=gl(n);let s=0;for(let i=0;i<n;i++)for(let j=0;j<n;j++)s+=w[i]*w[j]*F((b-a)/2*x[i]+(a+b)/2,(d-c)/2*x[j]+(c+d)/2);return s*(b-a)*(d-c)/4}
 if(m==='trap'){const N=Math.max(n,2),hu=(b-a)/(N-1),hv=(d-c)/(N-1);let s=0;for(let i=0;i<N;i++)for(let j=0;j<N;j++)s+=(i%(N-1)?1:.5)*(j%(N-1)?1:.5)*F(a+i*hu,c+j*hv);return s*hu*hv}
 const hu=(b-a)/n,hv=(d-c)/n;let s=0;for(let i=0;i<n;i++)for(let j=0;j<n;j++)s+=F(a+(i+.5)*hu,c+(j+.5)*hv);return s*hu*hv};
const nodos=(D,m,n)=>{const[a,b,c,d]=D,L=[];if(m==='gauss'){const{x}=gl(n);for(const s of x)for(const t of x)L.push([(b-a)/2*s+(a+b)/2,(d-c)/2*t+(c+d)/2])}else if(m==='trap'){const N=Math.max(n,2);for(let i=0;i<N;i++)for(let j=0;j<N;j++)L.push([a+i*(b-a)/(N-1),c+j*(d-c)/(N-1)])}else for(let i=0;i<n;i++)for(let j=0;j<n;j++)L.push([a+(i+.5)*(b-a)/n,c+(j+.5)*(d-c)/n]);return L};
SF.silla.ex=regla(SF.silla.dS,SF.silla.D,'gauss',48);
const proj=(yaw,P)=>{const t=yaw*Math.PI/180,c=Math.cos(t),s=Math.sin(t),[x,y,z]=P;return[c*x-s*y,.88*z-.42*(s*x+c*y)]};
const NM={mid:'Punto medio',trap:'Trapecio',gauss:'Gauss–Legendre'},CM={mid:A,trap:V,gauss:G};
S.superficies_cubatura={title:'Área de superficies y cubatura',short:'Malla de parámetros, paralelogramos tangentes y reglas de producto.',
eq:[R`A(S)=\iint_D\|\mathbf r_u\times\mathbf r_v\|\,du\,dv`,R`\iint g\approx\sum_{i,j}w_iw_j\,g(u_i,v_j)`],
controls:[seg('surf','Superficie',[['esfera','Esfera'],['antena','Antena'],['silla','Cubierta en silla']],'esfera'),seg('method','Regla',[['mid','Punto medio'],['trap','Trapecio'],['gauss','Gauss']],'mid'),rng('n','Nodos por eje $n$',2,30,1,4),rng('yaw','Giro de la vista',-180,180,1,35,v=>v+R`^\circ`)],
cases:[['Esfera gruesa',{surf:'esfera',method:'mid',n:3}],['Gauss en la antena',{surf:'antena',method:'gauss',n:4}],['Cubierta con trapecio',{surf:'silla',method:'trap',n:9}]],anim:['n',2,30,1],
calc:p=>{const s=SF[p.surf],ap=regla(s.dS,s.D,p.method,p.n),ev=p.method==='trap'?Math.max(p.n,2)**2:p.n*p.n;return{s,ap,ex:s.ex,err:Math.abs(ap-s.ex),ev}},
views:[{tab:'Superficie y malla',note:'Cada celda de la malla de parámetros se convierte en un trozo curvo; el paralelogramo ámbar es su aproximación tangente.',noX:true,noY:true,xlab:'',ylab:'',
 scene:(d,p)=>{const s=d.s,[a,b,c,e]=s.D,P=(u,v)=>proj(p.yaw,s.r(u,v).map(q=>q*s.k)),m=Math.min(p.n,24);return{x:[-1.6,1.6],y:[-1.25,1.25],equal:true,draw:o=>{
  for(let i=0;i<=m;i++){const u=a+(b-a)*i/m;o.poly(Array.from({length:61},(_,j)=>P(u,c+(e-c)*j/60)),D,{w:1});const v=c+(e-c)*i/m;o.poly(Array.from({length:61},(_,j)=>P(a+(b-a)*j/60,v)),D,{w:1})}
  const i0=Math.floor(m/3),j0=Math.floor(m/4),hu=(b-a)/m,hv=(e-c)/m,u0=a+i0*hu,v0=c+j0*hv,h=1e-5,r0=s.r(u0,v0),ru=s.r(u0+h,v0).map((q,k)=>(q-r0[k])/h*hu),rv=s.r(u0,v0+h).map((q,k)=>(q-r0[k])/h*hv),
  Q=[r0,r0.map((q,k)=>q+ru[k]),r0.map((q,k)=>q+ru[k]+rv[k]),r0.map((q,k)=>q+rv[k])].map(q=>proj(p.yaw,q.map(z=>z*s.k)));o.poly(Q,A,{close:true,fill:'#f5b54466',w:2})}}}},
 {tab:'Plano de parámetros',xlab:'primer parámetro',ylab:'segundo parámetro',note:R`El color es el factor de estiramiento $\|\mathbf r_u\times\mathbf r_v\|$; los puntos son los nodos de la regla.`,
 scene:(d,p)=>{const[a,b,c,e]=d.s.D,mx=(b-a)*.04,my=(e-c)*.04;return{x:[a-mx,b+mx],y:[c-my,e+my],draw:o=>{o.heat((u,v)=>u>=a&&u<=b&&v>=c&&v<=e?d.s.dS(u,v):NaN,{name:R`$\|\mathbf r_u\times\mathbf r_v\|$`});o.rect(a,c,b,e,'none',I);
  for(const[u,v]of nodos(d.s.D,p.method,p.n))o.dot(u,v,CM[p.method],p.n>16?2:3.5)}}}},
 {tab:'Error y costo',xlab:'evaluaciones (escala log)',ylab:'error absoluto',note:'Para integrandos suaves, la regla de Gauss converge mucho más rápido que las reglas de punto medio y trapecio, cuyo error baja como $1/n^2$.',
 legend:[[A,'punto medio'],[V,'trapecio'],[G,'Gauss']],
 scene:(d,p)=>({x:[.5,3.1],y:[-15,1.5],xlog:true,ylog:true,draw:o=>{for(const m of['mid','trap','gauss']){const L=[];for(let n=2;n<=30;n++){const q=Math.max(Math.abs(regla(d.s.dS,d.s.D,m,n)-d.ex),1e-15);L.push([n*n,q])}o.poly(L,CM[m],{w:m===p.method?3.2:1.5})}
  o.dot(d.ev,Math.max(d.err,1e-15),CM[p.method],7)}})},
 {tab:'Tabla',table:(d,p)=>[['Regla','Evaluaciones','Área aproximada','Error'],['mid','trap','gauss'].map(m=>{const q=regla(d.s.dS,d.s.D,m,p.n);return[NM[m],String(m==='trap'?Math.max(p.n,2)**2:p.n*p.n),f(q,8),e(Math.abs(q-d.ex),2)]})]}],
values:(d,p)=>[['Área aproximada',f(d.ap,6)],['Área de referencia',f(d.ex,6)],['Error',e(d.err,2)],['Evaluaciones',String(d.ev)]],
msg:(d,p)=>p.surf==='esfera'?R`En la esfera el factor es $\sin\varphi$: los nodos cerca de los polos pesan poco. Con $${p.n}$ nodos por eje, ${NM[p.method]} se equivoca en ${e(d.err,1)}.`:
 p.surf==='antena'?R`La antena con $f=1.2$ m y apertura de radio $1.5$ m tiene unos $7.72$ m² de superficie; la apertura plana tiene $7.07$ m².`:R`La cubierta mide unos $431.6$ m² sobre una planta de $400$ m². El integrando es suave, por eso Gauss alcanza el redondeo con pocos nodos.`,
notes:[R`La regla de producto con $n$ nodos por eje usa $n^2$ evaluaciones en dos dimensiones y $n^d$ en dimensión $d$.`,R`El área no depende de la parametrización, pero la exactitud de una regla sí: en la esfera el trapecio aprovecha la periodicidad en $\theta$.`],
quiz:[Q(R`Con la regla de Gauss de $n$ nodos por eje, ¿para qué polinomios es exacta en cada variable?`,[R`grado hasta $n$`,R`grado hasta $2n-1$`,R`grado hasta $n^2$`],1,'Es la misma propiedad de la regla de una variable.'),
 Q('Al pasar del punto medio con $n=8$ a $n=16$, el error se divide aproximadamente entre',['$2$','$4$','$16$'],1,R`El error de la regla de producto del punto medio es de orden $h^2$.`)]};
}

/* ───── vectores: producto punto, proyección, normas y equilibrio ───── */
{const R=String.raw,rad=Math.PI/180;
const nrm=(x,y,k)=>k==='1'?Math.abs(x)+Math.abs(y):k==='inf'?Math.max(Math.abs(x),Math.abs(y)):Math.hypot(x,y);
const bola=k=>k==='1'?[[1,0],[0,1],[-1,0],[0,-1],[1,0]]:k==='inf'?[[1,1],[-1,1],[-1,-1],[1,-1],[1,1]]:Array.from({length:121},(_,i)=>[Math.cos(i*Math.PI/60),Math.sin(i*Math.PI/60)]);
const flecha=(a,x0,y0,x1,y1,c,w=3)=>{a.line(x0,y0,x1,y1,c,{w});const h=Math.atan2(y1-y0,x1-x0),s=.18;for(const k of[2.7,-2.7])a.line(x1,y1,x1+s*Math.cos(h+k),y1+s*Math.sin(h+k),c,{w})};
S.vectores_proyeccion={title:'Producto punto, proyecciones y normas',short:'Arrastra dos vectores: ángulo, proyección, normas y un problema de equilibrio.',
eq:[R`u\cdot v=\|u\|_2\|v\|_2\cos\theta`,R`\operatorname{proy}_vu=\dfrac{u\cdot v}{v\cdot v}\,v`],
controls:[rng('ux','$u_1$',-3,3,.05,2.5),rng('uy','$u_2$',-3,3,.05,1),rng('vx','$v_1$',-3,3,.05,1),rng('vy','$v_2$',-3,3,.05,2),seg('norma','Norma',[['1','$\\|\\cdot\\|_1$'],['2','$\\|\\cdot\\|_2$'],['inf','$\\|\\cdot\\|_\\infty$']],'2'),
 rng('al',R`Ángulo del cable izquierdo $\alpha$`,1,89,1,30,v=>v+R`^\circ`),rng('be',R`Ángulo del cable derecho $\beta$`,1,89,1,30,v=>v+R`^\circ`)],
cases:[['Ortogonales',{ux:2,uy:1,vx:-1,vy:2}],['Ángulo obtuso',{ux:2.5,uy:.5,vx:-1.5,vy:1}],['Cables casi horizontales',{al:5,be:5}]],
calc:p=>{const dot=p.ux*p.vx+p.uy*p.vy,nu=Math.hypot(p.ux,p.uy),nv=Math.hypot(p.vx,p.vy),c=nv>1e-9?dot/(nv*nv):0,px=c*p.vx,py=c*p.vy,th=nu*nv>1e-12?Math.acos(Math.max(-1,Math.min(1,dot/(nu*nv)))):NaN,
 W=200,a=p.al*rad,b=p.be*rad,T1=W*Math.cos(b)/Math.sin(a+b),T2=W*Math.cos(a)/Math.sin(a+b);return{dot,nu,nv,px,py,th,W,a,b,T1,T2}},
views:[{tab:'Producto punto y proyección',xlab:'$x_1$',ylab:'$x_2$',note:'Arrastre las puntas de $u$ y $v$. La proyección es la sombra de $u$ sobre la recta de $v$; el residuo es perpendicular a $v$.',
 legend:[[B,'$u$'],[A,'$v$'],[G,R`$\operatorname{proy}_vu$`],[P,'residuo','dash']],
 scene:(d,p)=>({x:[-3.4,3.4],y:[-3.2,3.2],equal:true,handles:[{x:p.ux,y:p.uy,c:B,drag:(x,y)=>({ux:x,uy:y})},{x:p.vx,y:p.vy,c:A,drag:(x,y)=>({vx:x,vy:y})}],
  draw:a=>{if(d.nv>1e-9)a.line(-4*p.vx/d.nv,-4*p.vy/d.nv,4*p.vx/d.nv,4*p.vy/d.nv,D,{w:1,dash:'3 4'});flecha(a,0,0,p.vx,p.vy,A);flecha(a,0,0,p.ux,p.uy,B);flecha(a,0,0,d.px,d.py,G,2.4);a.line(d.px,d.py,p.ux,p.uy,P,{w:1.8,dash:'5 4'})}})},
 {tab:'Normas',xlab:'$x_1$',ylab:'$x_2$',note:'La figura es la bola unitaria de la norma elegida: los vectores de norma uno. El vector $u$ escalado a norma uno cae sobre ella.',
 scene:(d,p)=>{const n=nrm(p.ux,p.uy,p.norma)||1;return{x:[-3.4,3.4],y:[-3.2,3.2],equal:true,handles:[{x:p.ux,y:p.uy,c:B,drag:(x,y)=>({ux:x,uy:y})}],
  draw:a=>{for(const k of['1','2','inf'])a.poly(bola(k),k===p.norma?G:D,{w:k===p.norma?2.6:1});flecha(a,0,0,p.ux,p.uy,B);a.dot(p.ux/n,p.uy/n,G,6)}}}},
 {tab:'Equilibrio de una lámpara',xlab:'$x$',ylab:'$y$',note:R`Las tres fuerzas suman cero. Baje los ángulos de los cables: cuando $\alpha+\beta\to0$, las tensiones crecen sin límite.`,legend:[[B,'$T_1$'],[A,'$T_2$'],[P,'peso']],
 scene:(d,p)=>{const k=1/200;return{x:[-2.2,2.2],y:[-1.6,1.6],equal:true,draw:a=>{const t1=[-d.T1*Math.cos(d.a)*k,d.T1*Math.sin(d.a)*k],t2=[d.T2*Math.cos(d.b)*k,d.T2*Math.sin(d.b)*k],cl=v=>v.map(z=>Math.max(-2.1,Math.min(2.1,z)));
  flecha(a,0,0,...cl(t1),B);flecha(a,0,0,...cl(t2),A);flecha(a,0,0,0,-d.W*k,P);a.dot(0,0,I,6)}}}}],
values:(d,p)=>[[R`$u\cdot v$`,f(d.dot,3)],[R`$\theta$`,Number.isFinite(d.th)?f(d.th/rad,1)+R`^\circ`:'no definido'],[R`$\|u\|_1,\ \|u\|_2,\ \|u\|_\infty$`,[f(nrm(p.ux,p.uy,'1'),3),f(d.nu,3),f(nrm(p.ux,p.uy,'inf'),3)].join(', ')],[R`$T_1,\ T_2$ (N)`,f(d.T1,1)+', '+f(d.T2,1)]],
msg:(d,p)=>Math.abs(d.dot)<1e-9?R`$u\cdot v=0$: los vectores son ortogonales y la proyección es el vector cero.`:d.dot<0?R`$u\cdot v<0$: el ángulo es obtuso y la proyección apunta en sentido contrario a $v$.`:R`Con los cables a $${p.al}^\circ$ y $${p.be}^\circ$ la lámpara de 200 N exige tensiones de $${f(d.T1,0)}$ y $${f(d.T2,0)}$ N.`,
notes:[R`La desigualdad de Cauchy–Schwarz, $|u\cdot v|\le\|u\|_2\|v\|_2$, garantiza que el coseno esté entre $-1$ y $1$.`,R`Las normas $\|\cdot\|_1$, $\|\cdot\|_2$ y $\|\cdot\|_\infty$ miden distinto pero son equivalentes: $\|u\|_\infty\le\|u\|_2\le\|u\|_1\le2\|u\|_\infty$ en el plano.`],
quiz:[Q(R`Si $u\cdot v<0$, el ángulo entre $u$ y $v$ es`,['agudo','recto','obtuso'],2,R`$\cos\theta<0$.`),Q('Con cables a 5° de la horizontal, cada tensión es aproximadamente',['la mitad del peso','el peso','casi seis veces el peso'],2,R`$T=\frac{W}{2\sin5^\circ}\approx5.7\,W$.`)]};
}

window.SIMS=S})();
