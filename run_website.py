#!/usr/bin/env python3  
"""  
Doctor Management System - web version launcher  
-----------------------------------------------  
Run :  python run_website.py  
It starts a small local web server and opens the website in your browser.  
Press Ctrl+C in the terminal to stop the server.  
Logins : admin/admin123 , manager/manager123 , rahul/doctor123  
""" import http.server import socketserver import threading import webbrowser  
  
PORT = 8000  
  
PAGE = r'''<!DOCTYPE html>  
<html lang="en"><head><meta charset="utf-8">  
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">  
<title>Doctor Management System</title>  
<style>  
:root{--bg:#f4f7fa;--card:#fff;--tx:#1b2733;--mu:#64748b;--ac:#0f766e;--ac2:#e6f4f2;bd:#dbe3ea;--rd:#b91c1c;color-scheme:light;box-sizing:border-box;padding-top:env(safeareainset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}  
@media  	(prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#0f172a;card:#1e293b;--tx:#e2e8f0;--mu:#94a3b8;--ac:#2dd4bf;--ac2:#134e4a;--bd:#334155;rd:#f87171;color-scheme:dark}}  
:root[data-theme="dark"]{--bg:#0f172a;--card:#1e293b;--tx:#e2e8f0;--mu:#94a3b8;ac:#2dd4bf;--ac2:#134e4a;--bd:#334155;--rd:#f87171;color-scheme:dark} *{box-sizing:borderbox}html{scroll-padding-top:env(safe-area-inset-top,0px)} body{margin:0;background:var(-bg);color:var(--tx);font:15px/1.5  	system-ui,-applesystem,"Segoe UI",Roboto,sans-serif}  
header{background:var(--ac);color:#fff;padding:12px  	16px;display:flex;justify-content:space- 
between;align-items:center;gap:8px;flex-wrap:wrap}  
:root[data-theme="dark"] header,:root:not([data-theme="light"]) header{color:#042f2e} header b{font-size:17px}main{max-width:1100px;margin:0 auto;padding:16px} nav{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:14px} nav  	button{background:var(--card);color:var(--tx);border:1px  solid  var(--bd);padding:7px  
12px;border-radius:8px;cursor:pointer} nav button.on{background:var(--ac);color:#fff;border-color:var(--ac)}  .card{background:var(--card);border:1px  	solid  var(-bd);borderradius:12px;padding:16px;margin-bottom:14px}  h2{margin:0 0 10px;font-size:18px}  
.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;min-width:480px} th,td{text-align:left;padding:8px  	10px;border-bottom:1px  	solid  var(--bd);white- space:nowrap}th{color:var(--mu);font-weight:600;font-size:13px}  form,.row{display:flex;flex-wrap:wrap;gap:8px;align-items:end} label{display:flex;flexdirection:column;font-size:12px;color:var(--mu);gap:3px} input,select{padding:7px 9px;border:1px solid var(--bd);border-radius:7px;background:var(-bg);color:var(-tx);font:inherit;min-width:130px}  button.b{background:var(--ac);color:#fff;border:0;padding:8px 
 	14px;borderradius:7px;cursor:pointer;font:inherit}  
:root[data-theme="dark"] button.b,:root:not([data-theme="light"]) button.b{color:#042f2e} button.s{background:var(--ac2);color:var(--ac);border:0;padding:4px  	9px;borderradius:6px;cursor:pointer;margin-right:4px}  button.d{color:var(--rd)}  
.msg{background:var(--ac2);color:var(--ac);padding:9px  12px;borderradius:8px;marginbottom:12px}  
.stats{display:grid;grid-template-columns:repeat(autofit,minmax(140px,1fr));gap:10px;marginbottom:14px}  
.stat{background:var(--card);border:1px solid var(--bd);border-radius:12px;padding:12px}.stat b{font-size:26px;color:var(--ac);display:block}  
.bar{height:10px;background:var(--ac);border-radius:5px;display:inlineblock;verticalalign:middle}  
.login{max-width:380px;margin:8vh auto}.mu{color:var(--mu);font-size:13px}  
.tag{padding:2px 8px;border-radius:10px;background:var(--ac2);color:var(--ac);font-size:12px}  
</style></head><body>  
<div id="app"></div>  
<script> var  
K='dms_web_v1',DAYS=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'],ST=['Present','Absent','Late','O n Leave'];  
var DB,me=null,tab='',msg='',q=''; function today(){return new 
Date().toISOString().slice(0,10)} function nowT(){return new 
Date().toTimeString().slice(0,5)} function nid(){return ++DB.n} function save(){try{localStorage.setItem(K,JSON.stringify(DB))}catch(e){}} function seed(){  
 DB={n:0,depts:[],specs:[],users:[],docs:[],sched:[],leaves:[],att:[]};  
  
['Cardiology','Neurology','Orthopedics','Pediatrics','Dermatology','ENT'].forEach(function(n){D 
B.depts.push({id:nid(),name:n,desc:n+' care'})});  
 ['Interventional Cardiology','Neurology','Orthopedic Surgery','Pediatric Medicine','Clinical 
Dermatology','ENT Surgery'].forEach(function(n){DB.specs.push({id:nid(),name:n,desc:n})});  
 DB.users.push({id:nid(),name:'System Administrator',user:'admin',pw:'admin123',role:'admin'});  
 DB.users.push({id:nid(),name:'Hospital  
Management',user:'manager',pw:'manager123',role:'management'});  
 [['Dr. Rahul Kumar','rahul',0,'MBBS, MD, DM',8],['Dr. Vikram Sharma','vikram',1,'MBBS, MD',9],['Dr. Meera Nair','meera',2,'MBBS, MS',11],['Dr. Kiran Patel','kiran',3,'MBBS, 
MD',7],['Dr.  Sneha  Rao','sneha',4,'MBBS,  MD',6],['Dr.  Divya  Menon','divya',5,'MBBS, MS',8]].forEach(function(d,i){   var  
u={id:nid(),name:d[0],user:d[1],pw:'doctor123',role:'doctor',email:d[1]+'@hospital.com',phone:' 
98765010'+(10+i)};DB.users.push(u);   var  id=nid();DB.docs.push({id:id,uid:u.id,dept:DB.depts[d[2]].id,spec:DB.specs[d[2]].id,qual:d[3],e xp:d[4],active:true});  DAYS.slice(0,5).forEach(function(day){DB.sched.push({id:nid(),did:id,day:day,s:'09:00',e:'17:0 
0'})})});  save()} function  load(){try{DB=JSON.parse(localStorage.getItem(K))}catch(e){DB=null}if(!DB||!DB.docs)seed 
()} function $(id){return document.getElementById(id).value}  
function  	esc(s){return  
String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot ;'}[c]})} function by(t,id){return DB[t].find(function(r){return r.id==id})} function user(d){return by('users',d.uid)} function dn(id){var d=by('docs',id);return d?user(d).name:'?'} function nm(t,id){var r=by(t,id);return r?r.name:'-'} function myDoc(){return 
DB.docs.find(function(d){return d.uid==me.id})} function tbl(h,rows){if(!rows.length)return'<p class="mu">Nothing to show.</p>';return'<div 
class="scroll"><table><tr>'+h.map(function(x){return'<th>'+x+'</th>'}).join('')+'</tr>'+rows.ma p(function(r){return'<tr>'+r.map(function(c){return'<td>'+c+'</td>'}).join('')+'</tr>'}).join('')+'</ table></div>'}  function opts(t,sel){return DB[t].map(function(r){return'<option value="'+r.id+'"'+(r.id==sel?' selected':'')+'>'+esc(r.name)+'</option>'}).join('')}  
function  	docOpts(){return  	DB.docs.map(function(d){return'<option value="'+d.id+'">'+esc(user(d).name)+'</option>'}).join('')}  function btn(l,fn,c){return'<button class="s '+(c||'')+'" onclick="'+fn+'">'+l+'</button>'} function say(m){msg=m;go()} function fmtT(t){return t?t:'-'}  
  
/* ---------- actions ---------- */ var A={  login:function(e){e.preventDefault();var  	u=DB.users.find(function(x){return 
x.user==$('lu').trim().toLowerCase()&&x.pw==$('lp')});    if(!u){msg='Invalid username or password.';return go()}   if(u.role=='doctor'&&!DB.docs.find(function(d){return d.uid==u.id}).active){msg='This doctor  account is inactive. Contact the administrator.';return go()}    me=u;tab=TABS[u.role][0];msg='';go()},  logout:function(){me=null;msg='';go()},  addDoc:function(e){e.preventDefault();var un=$('f_user').trim().toLowerCase();   if(!/^[a-z0-9_.]{3,20}$/.test(un))return say('Username: 3-20 chars (letters, digits, _ or .).');   if(DB.users.some(function(x){return x.user==un}))return say('That username is already taken.');   if($('f_pw').length<6)return say('Password must be at least 6 characters.');   var  u={id:nid(),name:$('f_name').trim(),user:un,pw:$('f_pw'),role:'doctor',email:$('f_email'),phone:$ ('f_phone')};DB.users.push(u);  
   
DB.docs.push({id:nid(),uid:u.id,dept:+$('f_dept'),spec:+$('f_spec'),qual:$('f_qual'),exp:+$('f_exp 
')||0,active:true});save();say('Doctor registered.')},  toggle:function(id){var d=by('docs',id);d.active=!d.active;save();go()},  delDoc:function(id){if(!confirm('Delete  this 
 	doctor  and  	all  	their  records?'))return;var  
d=by('docs',id);  
  ['sched','leaves','att'].forEach(function(t){DB[t]=DB[t].filter(function(r){return r.did!=id})});  
  DB.users=DB.users.filter(function(u){return  
u.id!=d.uid});DB.docs=DB.docs.filter(function(x){return  x.id!=id});save();say('Doctor deleted.')},   addCat:function(t,e){e.preventDefault();var  n=$('c_name').trim();if(DB[t].some(function(r){return  
r.name.toLowerCase()==n.toLowerCase()}))return say('Already exists.');   
DB[t].push({id:nid(),name:n,desc:$('c_desc')});save();say('Added.')},  delCat:function(t,id){var  k=t=='depts'?'dept':'spec';if(DB.docs.some(function(d){return  d[k]==id}))return say('Cannot delete: doctors are still assigned.');   DB[t]=DB[t].filter(function(r){return r.id!=id});save();say('Deleted.')},  addRoster:function(e){e.preventDefault();var did=+$('r_doc'),s=$('r_s'),en=$('r_e'),out=[];   if(en<=s)return say('End time must be after start time.');  
  DAYS.forEach(function(d,i){if(!document.getElementById('d'+i).checked)return;    var c=DB.sched.some(function(x){return x.did==did&&x.day==d&&s<x.e&&x.s<en});    if(c)out.push(d+' conflict');else{DB.sched.push({id:nid(),did:did,day:d,s:s,e:en});out.push(d+'  added')}});  
  save();say(out.join(', 	')||'Select 	at 	least 	one 	day.')},  delSlot:function(id){DB.sched=DB.sched.filter(function(x){return 	x.id!=id});save();go()},  decide:function(id,st){by('leaves',id).status=st;save();go()},  apply:function(e){e.preventDefault();var d=myDoc(),f=$('l_f'),t=$('l_t');   if(f<today())return say('Start date cannot be in the past.');if(t<f)return say('End date cannot be  before start date.');    if(DB.leaves.some(function(l){return  
l.did==d.id&&l.status!='Rejected'&&f<=l.to&&l.from<=t}))return say('Overlaps with an existing request.');  
  DB.leaves.push({id:nid(),did:d.id,from:f,to:t,reason:$('l_r'),status:'Pending'});save();say('Leave request submitted.')},   cancel:function(id){DB.leaves=DB.leaves.filter(function(l){return l.id!=id});save();go()},   checkin:function(){var  	d=myDoc(),r=DB.att.find(function(a){return a.did==d.id&&a.date==today()});    if(r)return  	say('Already  checked  	in 
today.');DB.att.push({id:nid(),did:d.id,date:today(),status:'Present',in:nowT(),out:''});save();say(' Checked in at '+nowT())},   checkout:function(){var  	d=myDoc(),r=DB.att.find(function(a){return a.did==d.id&&a.date==today()});    if(!r)return  say('Check  	in  	first.');if(r.out)return  say('Already  checked out.');r.out=nowT();save();say('Checked out at '+nowT())},   mark:function(e){e.preventDefault();var  did=+$('a_doc'),dt=$('a_date'),r=DB.att.find(function(a){return a.did==did&&a.date==dt});  
  var  	o={status:$('a_st'),in:$('a_in'),out:$('a_out')};if(o.in&&o.out&&o.out<=o.in)return  
say('Check-out must be after check-in.');    if(r)Object.assign(r,o);else  DB.att.push(Object.assign({id:nid(),did:did,date:dt},o));save();say('Attendance saved.')},  reset:function(){if(confirm('Reset all data to the sample data?')){seed();me=null;go()}},  setTab:function(t){tab=t;msg='';q='';go()},  search:function(v){q=v.toLowerCase();go();var  i=document.getElementById('q');if(i){i.focus();i.setSelectionRange(v.length,v.length)}}  }; var  
TABS={admin:['Doctors','Departments','Specializations','Roster','Leaves','Attendance','Reports'], doctor:['Profile','Roster','Attendance','Leave'],management:['Reports']};  
  
/* ---------- views ---------- */ var 
V={};  
V.Doctors=function(){  var  rows=DB.docs.filter(function(d){return(user(d).name+nm('depts',d.dept)+nm('specs',d.spec)).toL owerCase().indexOf(q)>=0}).map(function(d){var u=user(d);    return[d.id,esc(u.name),esc(nm('depts',d.dept)),esc(nm('specs',d.spec)),esc(d.qual),d.exp+'  yrs',esc(u.email||''),'<span class="tag">'+(d.active?'Active':'Inactive')+'</span>',btn(d.active?'Deactivate':'Activate','A.toggl e('+d.id+')')+btn('Delete','A.delDoc('+d.id+')','d')]});  
 return'<div 	class="card"><h2>Register 	doctor</h2><form onsubmit="A.addDoc(event)"><label>Full 	name<input 	id="f_name" required></label><label>Username<input id="f_user" required></label><label>Password<input id="f_pw" type="password" required></label><label>Email<input id="f_email" type="email" required></label><label>Phone<input 	id="f_phone" 	required pattern="\\+?\\d{7,15}"></label><label>Department<select id="f_dept">'+opts('depts')+'</select></label><label>Specialization<select id="f_spec">'+opts('specs')+'</select></label><label>Qualification<input 	id="f_qual" required></label><label>Experience (yrs)<input id="f_exp" type="number" min="0" max="60" value="0"></label><button class="b">Register</button></form></div>'+  
 '<div class="card"><h2>Doctors</h2><label>Search<input id="q" value="'+esc(q)+'" oninput="A.search(this.value)" placeholder="name / department / 
specialization"></label>'+tbl(['ID','Name','Department','Specialization','Qualification','Experienc e','Email','Status',''],rows)+'</div>'};  function cat(t,label){return function(){  var k=t=='depts'?'dept':'spec';  
 return'<div class="card"><h2>Add '+label+'</h2><form onsubmit="A.addCat(\''+t+'\',event)"><label>Name<input id="c_name" 
required></label><label>Description<input id="c_desc"></label><button  class="b">Add</button></form></div><div class="card"><h2>'+label+'s</h2>'+  
  
tbl(['ID','Name','Description','Doctors',''],DB[t].map(function(r){return[r.id,esc(r.name),esc(r.desc 
),DB.docs.filter(function(d){return  d[k]==r.id}).length,btn('Delete','A.delCat(\''+t+'\','+r.id+')','d')]}))+'</div>'}};  
V.Departments=cat('depts','Department');V.Specializations=cat('specs','Specialization'); function  rosterRows(list,del){return  list.slice().sort(function(a,b){return  a.didb.did||DAYS.indexOf(a.day)- 
DAYS.indexOf(b.day)}).map(function(s){return[esc(dn(s.did)),s.day,s.s,s.e].concat(del?[btn('Del ete','A.delSlot('+s.id+')','d')]:[])})} V.Roster=function(){  
 if(me.role=='doctor'){var  	d=myDoc();return'<div  	class="card"><h2>My  	duty 
roster</h2>'+tbl(['Doctor','Day','Start','End'],rosterRows(DB.sched.filter(function(s){return s.did==d.id})))+'</div>'}  
 return'<div 	class="card"><h2>Add 	roster 	slots</h2><form onsubmit="A.addRoster(event)"><label>Doctor<select id="r_doc">'+docOpts()+'</select></label><label>Start<input 	id="r_s" 	type="time" value="09:00"></label><label>End<input id="r_e" type="time"  value="17:00"></label>'+DAYS.map(function(d,i){return'<label><span>'+d+'</span><input  type="checkbox"  	id="d'+i+'"  	style="min-width:0"'+(i<5?' checked':'')+'></label>'}).join('')+'<button  class="b">Add</button></form><p class="mu">Overlapping shifts for the same doctor and day are rejected.</p></div><div class="card"><h2>Full roster</h2>'+tbl(['Doctor','Day','Start','End',''],rosterRows(DB.sched,1))+'</div>'};  function  	leaveRows(list,fn){return 
list.map(function(l){return[esc(dn(l.did)),l.from,l.to,Math.round((new 	Date(l.to)-new 
Date(l.from))/864e5)+1,esc(l.reason),'<span class="tag">'+l.status+'</span>'].concat([fn(l)])})}  V.Leaves=function(){return'<div  	class="card"><h2>Leave requests</h2>'+tbl(['Doctor','From','To','Days','Reason','Status',''],leaveRows(DB.leaves,function( l){return  
l.status=='Pending'?btn('Approve','A.decide('+l.id+',\'Approved\')')+btn('Reject','A.decide('+l.id+' ,\'Rejected\')','d'):''}))+'</div>'};  
V.Leave=function(){var d=myDoc();return'<div class="card"><h2>Apply for leave</h2><form onsubmit="A.apply(event)"><label>From<input 	id="l_f" 	type="date" 	value="'+today()+'" required></label><label>To<input 	id="l_t" 	type="date" 	value="'+today()+'" required></label><label>Reason<input 	id="l_r" 	required></label><button class="b">Submit</button></form></div><div class="card"><h2>My leave  requests</h2>'+tbl(['Doctor','From','To','Days','Reason','Status',''],leaveRows(DB.leaves.filter(fun ction(l){return  	l.did==d.id}),function(l){return  
l.status=='Pending'?btn('Cancel','A.cancel('+l.id+')','d'):''}))+'</div>'};  function  	attRows(list){return  list.slice().sort(function(a,b){return 
 a.date<b.date?1:1}).map(function(a){return[a.date,esc(dn(a.did)),a.status,fmtT(a.in),fmtT (a.out)]})} V.Attendance=function(){  if(me.role=='doctor'){var d=myDoc();return'<div class="card"><h2>Mark attendance</h2><div class="row"><button class="b" onclick="A.checkin()">Check-in</button><button class="b" onclick="A.checkout()">Checkout</button></div></div><div  class="card"><h2>My attendance</h2>'+tbl(['Date','Doctor','Status','Checkin','Checkout'],attRows(DB.att.filter(function(a){return a.did==d.id})))+'</div>'}  
 return'<div  	class="card"><h2>Mark  	/  	edit  	attendance</h2><form onsubmit="A.mark(event)"><label>Doctor<select id="a_doc">'+docOpts()+'</select></label><label>Date<input  id="a_date"  type="date" value="'+today()+'"></label><label>Status<select id="a_st">'+ST.map(function(s){return'<option>'+s+'</option>'}).join('')+'</select></label><lab el>Check-in<input  id="a_in"  type="time"></label><label>Check-out<input  id="a_out" type="time"></label><button  class="b">Save</button></form></div><div class="card"><h2>All  attendance</h2>'+tbl(['Date','Doctor','Status','Checkin','Checkout'],attRows(DB.att))+'</div>'};  
V.Profile=function(){var  	d=myDoc(),u=user(d);return'<div  	class="card"><h2>My profile</h2>'+tbl(['Field','Value'],[['Name',esc(u.name)],['Username',esc(u.user)],['Email',esc(u.e mail)],['Phone',esc(u.phone)],['Department',esc(nm('depts',d.dept))],['Specialization',esc(nm('spe cs',d.spec))],['Qualification',esc(d.qual)],['Experience',d.exp+' years']])+'</div>'}; V.Reports=function(){  var a=DB.docs.filter(function(d){return 
d.active}).length,tot=DB.docs.length;   var  	st=[['Total 
 doctors',tot],['Active',a],['Inactive',tota],['Departments',DB.depts.length],['Specializations', DB.specs.length],['Roster  slots',DB.sched.length],['Pending  leaves',DB.leaves.filter(function(l){return l.status=='Pending'}).length]];   var  dist=DB.depts.map(function(r){var  n=DB.docs.filter(function(d){return d.dept==r.id}).length;return[esc(r.name),n,'<span  class="bar" style="width:'+(tot?n/tot*160:0)+'px"></span>']});   var  at=DB.docs.map(function(d){var  rs=DB.att.filter(function(x){return 
x.did==d.id});return[esc(dn(d.id))].concat(ST.map(function(s){return rs.filter(function(x){return x.status==s}).length}),[rs.length])});  
 var  	lv=DB.docs.map(function(d){var  	ls=DB.leaves.filter(function(l){return  
l.did==d.id});return[esc(dn(d.id))].concat(['Pending','Approved','Rejected'].map(function(s){retu rn ls.filter(function(l){return l.status==s}).length}))});   return'<div  class="stats">'+st.map(function(s){return'<div class="stat"><b>'+s[1]+'</b>'+s[0]+'</div>'}).join('')+'</div><div class="card"><h2>Department-wise distribution</h2>'+tbl(['Department','Doctors',''],dist)+'</div><div class="card"><h2>Attendance summary</h2>'+tbl(['Doctor'].concat(ST,['Total']),at)+'</div><div  class="card"><h2>Leave summary</h2>'+tbl(['Doctor','Pending','Approved','Rejected'],lv)+'</div>'};  
  
function go(){  var app=document.getElementById('app');  
 if(!me){app.innerHTML='<div  	class="login  	card"><h2>Doctor  	Management  System</h2>'+(msg?'<div class="msg">'+msg+'</div>':'')+'<form onsubmit="A.login(event)" style="flex-direction:column;align-items:stretch"><label>Username<input 	id="lu" 	required autocomplete="username"></label><label>Password<input id="lp" type="password" required autocomplete="current-password"></label><button class="b">Login</button></form></div>';return}  
 app.innerHTML='<header><b>Doctor  	Management  	System</b><span>'+esc(me.name)+'  
('+me.role+')  <button  class="s" onclick="A.logout()">Logout</button>'+(me.role=='admin'?'<button  class="s" onclick="A.reset()">Reset data</button>':'')+'</span></header><main><nav>'+TABS[me.role].map(function(t){return'<but ton  class="'+(t==tab?'on':'')+'"  onclick="A.setTab(\''+t+'\')">'+t+'</button>'}).join('')+'</nav>'+(msg?'<div class="msg">'+esc(msg)+'</div>':'')+V[tab]()+'<p class="mu">Demo build: data and plain-text demo passwords are stored in this browser only.</p></main>'}  load();go();  
</script></body></html>  
'''.encode("utf-8")  
  
  
class Handler(http.server.BaseHTTPRequestHandler):     def do_GET(self):  
        self.send_response(200)         self.send_header("ContentType", "text/html; charset=utf-8")         self.send_header("Content-Length", str(len(PAGE)))         self.end_headers()         self.wfile.write(PAGE)  
  
    def log_message(self, *args):         
pass  
  
  
def main():  
    socketserver.TCPServer.allow_reuse_address = True     with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as server:  
        url = f"http://127.0.0.1:{PORT}/"         print(f"Doctor Management System running at {url}")         print("Press Ctrl+C to stop.")         threading.Timer(0.8, lambda: webbrowser.open(url)).start()         try:  
            server.serve_forever()         except KeyboardInterrupt:             
print("\nServer stopped.")  
  
  
if __name__ == "__main__":     
main()  
  
