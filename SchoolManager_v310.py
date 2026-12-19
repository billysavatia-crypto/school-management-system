import json,os,sys,tkinter as tk,hashlib
from tkinter import ttk,messagebox
from datetime import datetime,timedelta
import re,webbrowser,tempfile,csv,calendar
if getattr(sys,'frozen',False): BASE_DIR=os.path.dirname(sys.executable)
else: BASE_DIR=os.path.dirname(__file__)
DATA_FILE=os.path.join(BASE_DIR,"school_data.json")
def load_data():
 d={"students":[],"teachers":[],"visitors":[],"archived_students":[],"finance":[],"notifications":[],"reports":[],"sms_log":[],"sms_settings":{"enabled":True,"provider":"Africa's Talking (Trial)","sender_id":"KAKAMEGA","api_key":"","username":""}}
 if not os.path.exists(DATA_FILE): return d
 try:
  with open(DATA_FILE) as f: x=json.load(f)
  if isinstance(x,list): d["students"]=x; return d
  for k in d:
   if k not in x: x[k]=[] if k!="sms_settings" else {"enabled":True,"provider":"Africa's Talking (Trial)","sender_id":"KAKAMEGA","api_key":"","username":""}
  return x
 except: return d
def save_data(d):
 with open(DATA_FILE,"w") as f: json.dump(d,f,indent=2)
data=load_data()
for _t in data.get("teachers",[]):
 _t.setdefault("attendance","Not In"); _t.setdefault("check_in",""); _t.setdefault("check_out",""); _t.setdefault("late_msg","")
for _s in data.get("students",[]):
 _s.setdefault("attendance","Not In"); _s.setdefault("check_in",""); _s.setdefault("check_out",""); _s.setdefault("date_joined",_s.get("created",""))
# ===== v3.0.3 LICENCE + AGREEMENT =====
LICENCE_FILE=os.path.join(BASE_DIR,"licence.json")
DEVELOPER_NAME="Billy Savatia Mapesa"; DEVELOPER_EMAIL="billysavatia@gmail.com"; DEVELOPER_PHONES="0707312143, 0102012157"; TRIAL_DAYS=30; MASTER_KEY="BILLY-2026-KAKAMEGA-UNLOCK"
def load_licence():
 if not os.path.exists(LICENCE_FILE): return {"first_run":datetime.now().strftime("%Y-%m-%d"),"accepted":False,"licensed":False,"licence_key":"","school_name":""}
 try:
  with open(LICENCE_FILE) as f: return json.load(f)
 except: return {"first_run":datetime.now().strftime("%Y-%m-%d"),"accepted":False,"licensed":False,"licence_key":"","school_name":""}
def save_licence(d):
 with open(LICENCE_FILE,"w") as f: json.dump(d,f,indent=2)
lic_data=load_licence()
def days_left_trial():
 try: first=datetime.strptime(lic_data.get("first_run",datetime.now().strftime("%Y-%m-%d")),"%Y-%m-%d").date()
 except: first=datetime.now().date()
 used=(datetime.now().date()-first).days; return max(0,TRIAL_DAYS-used),used
LICENCE_TEXT = 'SCHOOL MANAGER SYSTEM - SOFTWARE LICENCE AGREEMENT & TERMS OF USE\nVersion 3.0.3 | Effective: 2026 | For Licensed Schools Only\n\n\n1. PARTIES & ACCEPTANCE\nThis Agreement is between the School / Institution ("Licensee") and the Developer of School Manager System ("Licensor"). By ticking "I HAVE READ AND AGREE", installing, or using this system, you accept all terms below in full. If you do not agree, do not use the system.\n\n2. GRANT OF LICENCE\nThe Licensor grants a non-exclusive, non-transferable licence to use School Manager System for the internal administration of ONE school / institution named during setup, on computers owned or controlled by that school. The licence is for school management only.\n\n3. WHAT THE SYSTEM DOES\nLearner registration, attendance, staff management, visitors, finance records, CBE / CBC assessment reports, promotion, backup, bulk reports, downloads, SMS notifications, and data import/export. Features may be updated without removing core records.\n\n4. SCHOOL DATA OWNERSHIP\nAll learner, staff, parent, finance and report data entered by the school remains the property of the school. The Licensor does not claim ownership of school data. The school is responsible for accuracy of data entered.\n\n5. DATA PROTECTION & PRIVACY\n5.1 The school must handle learner data in line with the Data Protection Act, Kenya, and school policy.\n5.2 Learner names, photos, contacts, marks and fees are sensitive. Do not share logins, do not export data to unauthorised persons.\n5.3 The school must keep backups, restrict access to authorised staff only, and report any data breach to management immediately.\n5.4 SMS messages must only be sent to parents/guardians who have consented.\n\n6. ACCEPTABLE USE\nYou must NOT: (a) copy, resell, rent, share or redistribute the software or licence key; (b) remove copyright notices; (c) reverse-engineer, decompile or modify the code; (d) use the system for illegal, fraudulent or harmful purposes; (e) use it for another school without a separate licence; (f) upload viruses or attempt to bypass security.\n\n7. USER ACCOUNTS & SECURITY\nThe school admin is responsible for all accounts created under its licence. Keep passwords private, log out after use, lock shared computers, and change passwords when staff leave. Any action done under a school account is deemed authorised by the school.\n\n8. FEES, PAYMENTS & SCHOOL FINANCE RECORDS\nThe system records fees as entered by the school. It is a record-keeping tool, not a bank. The school must verify receipts, balances and reports before issuing them to parents. The Licensor is not liable for errors caused by wrong entry.\n\n9. CBE / CBC REPORTS & ACADEMIC RECORDS\nCBE reports, grading scales and comments are generated from marks entered by teachers. The school must verify marks, levels and promotion decisions before printing or sharing reports. The system does not replace teacher judgement or KNEC / KICD guidelines.\n\n10. BACKUP & AVAILABILITY\nThe school must backup regularly using Promote/Backup, and keep a copy off the computer (flash / drive / cloud). The Licensor is not liable for loss caused by failure to backup, power failure, virus, theft, or hardware failure.\n\n11. SMS SERVICES\nSMS depends on third-party providers, network and airtime/API credit. Delivery is not guaranteed. The school pays for its own SMS costs and must not send spam, abusive or misleading messages.\n\n12. SUPPORT & UPDATES\nSupport covers installation, setup, bug fixes and guidance on normal use. It does not cover training of new staff after handover, data recovery from un-backed-up computers, or hardware repair. Updates may add, change or remove features for improvement.\n\n13. INTELLECTUAL PROPERTY\nSchool Manager System, its name, logo, design, code and reports layout remain the property of the Licensor. This licence gives use, not ownership. No part may be copied or rebranded.\n\n14. TERMINATION\nThe licence ends if: the school breaches this Agreement, shares its licence, or stops using the system. On termination, the school must stop using the software and may keep its own exported data. Clauses on data, liability and IP survive termination.\n\n15. LIMITATION OF LIABILITY\nTo the maximum extent allowed by law, the Licensor is not liable for indirect loss, loss of profit, loss of data, or loss caused by misuse, wrong entry, or failure to backup. Total liability, if any, is limited to the licence fee paid for the current year.\n\n16. GOVERNING LAW\nThis Agreement is governed by the Laws of Kenya. Disputes will first be resolved by discussion, then mediation, then courts in Kenya.\n\n17. ENTIRE AGREEMENT\nThis document is the full agreement for School Manager System v3.0.3. It replaces any earlier verbal or small on-screen summary.\n\nBy ticking AGREE, the school confirms it has read, understood and accepted this full Agreement.\n'

def show_licence_window():
 left, used = days_left_trial()
 if left <= 0:
  win=tk.Tk(); win.title("TRIAL EXPIRED - Licence Required"); win.geometry("600x480"); win.configure(bg="#fdecea")
  tk.Label(win,text="TRIAL EXPIRED - 30 DAYS OVER",font=("Arial",16,"bold"),bg="#fdecea",fg="#d93025").pack(pady=15)
  tk.Label(win,text=f"Used: {used} days\nTo continue, get Licence Key from Developer.",font=("Arial",11),bg="#fdecea").pack()
  tk.Label(win,text=f"Developer: {DEVELOPER_NAME}\nEmail: {DEVELOPER_EMAIL}\nPhone: {DEVELOPER_PHONES}",font=("Arial",11,"bold"),bg="#fdecea",fg="#1a73e8").pack(pady=5)
  tk.Label(win,text="Enter Licence Key:",font=("Arial",11,"bold"),bg="#fdecea").pack(pady=(10,2)); key_e=tk.Entry(win,width=40,font=("Arial",12)); key_e.pack(pady=5)
  res={"ok":False}
  def try_key():
   k=key_e.get().strip()
   if k==MASTER_KEY or (k and k.startswith("BILLY-") and len(k)>=10):
    lic_data["licensed"]=True; lic_data["licence_key"]=k; save_licence(lic_data); messagebox.showinfo("Licensed!","Licence Accepted! License Forever."); res["ok"]=True; win.destroy()
   else: messagebox.showwarning("Wrong Key",f"Wrong Licence Key.\nContact: {DEVELOPER_EMAIL}\n{DEVELOPER_PHONES}")
  tk.Button(win,text="UNLOCK WITH LICENCE KEY",bg="#188038",fg="white",font=("Arial",11,"bold"),command=try_key).pack(pady=10)
  tk.Button(win,text="EXIT",bg="#d93025",fg="white",font=("Arial",11,"bold"),command=win.destroy).pack()
  tk.Label(win,text="Using without Licence = Developer can SUE you.",font=("Arial",9),bg="#fdecea",fg="#d93025").pack(pady=10); win.mainloop()
  return res["ok"]
 win=tk.Tk(); win.title("LICENCE AGREEMENT - Must Accept First - v3.0.3"); win.geometry("700x620"); win.configure(bg="white")
 tk.Label(win,text="🏫 SCHOOL MANAGEMENT SYSTEM v3.0.3",font=("Arial",16,"bold"),bg="white",fg="#1a73e8").pack(pady=(10,0))
 tk.Label(win,text=f"Developer: {DEVELOPER_NAME} | {DEVELOPER_EMAIL} | {DEVELOPER_PHONES}",font=("Arial",10,"bold"),bg="white",fg="#188038").pack()
 tk.Label(win,text=f"TRIAL: {left} days left of 30 days | Used: {used} days | First Run: {lic_data.get('first_run')}",font=("Arial",11,"bold"),bg="#fff3cd",fg="#856404").pack(fill="x",pady=5)
 txt=tk.Text(win,height=22,width=80,font=("Arial",10)); txt.pack(fill="both",expand=True,padx=10,pady=5); txt.insert("1.0",LICENCE_TEXT); txt.config(state="disabled")
 agree_var=tk.BooleanVar(value=False)
 tk.Checkbutton(win,text="☑️ I HAVE READ AND I AGREE - Trial 30 days only, Developer has full control, I can be SUED if I use without Licence.",variable=agree_var,font=("Arial",10,"bold"),bg="white",wraplength=650,justify="left").pack(pady=5)
 tk.Label(win,text="School Name (for Licence record):",font=("Arial",10,"bold"),bg="white").pack(anchor="w",padx=10)
 school_e=tk.Entry(win,width=50,font=("Arial",11)) ; school_e.insert(0,lic_data.get('school_name') or '') ; school_e.pack(fill="x",padx=10,pady=2)
 res={"ok":False}
 def accept():
  if not agree_var.get(): messagebox.showwarning("Tick Agree","Please tick 'I HAVE READ AND I AGREE' first."); return
  lic_data["accepted"]=True; lic_data["school_name"]=school_e.get().strip(); save_licence(lic_data); res["ok"]=True; win.destroy()
 def decline(): messagebox.showinfo("Declined","You declined. Programme will close."); win.destroy()
 bf=tk.Frame(win,bg="white"); bf.pack(pady=10)
 tk.Button(bf,text="✅ ACCEPT & CONTINUE",bg="#188038",fg="white",font=("Arial",12,"bold"),command=accept).pack(side="left",padx=10)
 tk.Button(bf,text="❌ DECLINE & EXIT",bg="#d93025",fg="white",font=("Arial",12,"bold"),command=decline).pack(side="left",padx=10)
 win.mainloop(); return res["ok"]
if not show_licence_window(): sys.exit(0)
# ===== v3.1.0 LOGIN + MULTI-USER =====
USERS_FILE=os.path.join(BASE_DIR,"users.json")
def hash_pw(pw): return hashlib.sha256(pw.encode()).hexdigest()
def load_users():
  import json as _j
  if not os.path.exists(USERS_FILE):
    d=[{"username":"admin","password":hash_pw("Admin@2026"),"fullname":"School Admin","role":"Admin"},{"username":"headteacher","password":hash_pw("Head@2026"),"fullname":"Headteacher","role":"Admin"},{"username":"secretary","password":hash_pw("Sec@2026"),"fullname":"School Secretary","role":"Bursar"},{"username":"teacher","password":hash_pw("Teacher@2026"),"fullname":"Class Teacher","role":"Teacher"},{"username":"bursar","password":hash_pw("Bursar@2026"),"fullname":"School Bursar","role":"Bursar"}]
    open(USERS_FILE,"w").write(_j.dumps(d,indent=2))
    return d
  try: return _j.load(open(USERS_FILE))
  except: return []
def save_users(u):
  import json as _j; open(USERS_FILE,"w").write(_j.dumps(u,indent=2))
CURRENT_USER={"username":"admin","fullname":"School Admin","role":"Admin"}
def show_login_window():
  win=tk.Tk(); win.title("LOGIN - School Manager v3.1.0"); win.geometry("480x460"); win.configure(bg="white"); win.resizable(False,False)
  tk.Label(win,text="SCHOOL MANAGER v3.1.0",font=("Arial",16,"bold"),bg="white",fg="#1a73e8").pack(pady=(18,0))
  tk.Label(win,text="Please Login to Continue",font=("Arial",11),bg="white").pack()
  tk.Label(win,text="Default logins:\nAdmin: admin / Admin@2026\nHeadteacher: headteacher / Head@2026\nSecretary: secretary / Sec@2026\nTeacher: teacher / Teacher@2026",font=("Arial",9),bg="#fff3cd",fg="#856404",justify="left").pack(fill="x",padx=15,pady=10)
  tk.Label(win,text="Username:",font=("Arial",11,"bold"),bg="white").pack(anchor="w",padx=30)
  ue=tk.Entry(win,width=35,font=("Arial",12)); ue.pack(padx=30,pady=3); ue.insert(0,"admin")
  tk.Label(win,text="Password:",font=("Arial",11,"bold"),bg="white").pack(anchor="w",padx=30)
  pe=tk.Entry(win,width=35,font=("Arial",12),show="*"); pe.pack(padx=30,pady=3)
  sv=tk.BooleanVar(value=False)
  tk.Checkbutton(win,text="Show password",variable=sv,command=lambda: pe.config(show="" if sv.get() else "*"),bg="white").pack(anchor="w",padx=30)
  res={"ok":False}
  def do_login(e=None):
    u=ue.get().strip(); p=pe.get().strip()
    for x in load_users():
      if x.get("username","").lower()==u.lower() and x.get("password")==hash_pw(p):
        CURRENT_USER.update(x); res["ok"]=True; win.destroy(); return
    messagebox.showwarning("Wrong Login","Wrong username or password.")
  tk.Button(win,text="LOGIN",bg="#188038",fg="white",font=("Arial",13,"bold"),width=20,command=do_login).pack(pady=12)
  tk.Button(win,text="EXIT",bg="#d93025",fg="white",font=("Arial",11,"bold"),command=win.destroy).pack()
  ue.focus_set(); win.bind("<Return>",do_login); win.mainloop(); return res["ok"]
if not show_login_window(): sys.exit(0)
COUNTRY_CODES={"Kenya +254":("+254",9,"7"),"Uganda +256":("+256",9,"7"),"Tanzania +255":("+255",9,"7"),"Rwanda +250":("+250",9,"7"),"Burundi +257":("+257",8,"6"),"DR Congo +243":("+243",9,"8"),"South Sudan +211":("+211",9,"9"),"Ethiopia +251":("+251",9,"9"),"Somalia +252":("+252",9,"6"),"Nigeria +234":("+234",10,"7"),"Ghana +233":("+233",9,"2"),"Egypt +20":("+20",10,"1"),"South Africa +27":("+27",9,"6"),"USA +1":("+1",10,""),"UK +44":("+44",10,"7"),"India +91":("+91",10,"6"),"Australia +61":("+61",9,"4"),"UAE +971":("+971",9,"5")}
STREAMS=["No Stream","Yellow","Green","Red","Blue","Purple","Orange","East","West","North","South","Central","A","B","C","D","E"]
CLASSES=["PP1","PP2","Grade 1","Grade 2","Grade 3","Grade 4","Grade 5","Grade 6","Grade 7","Grade 8","Grade 9","Form 1","Form 2","Form 3","Form 4"]
BOARDING=["Day Scholar","Boarder"]; YEARS=[str(y) for y in range(2015,2031)]; LATE_TIME="07:30"
def send_sms(to_phone,msg,kind="General",show_popup=False):
 st=data.get("sms_settings",{"enabled":True,"sender_id":"KAKAMEGA","api_key":"","username":""})
 if not st.get("enabled",True) or not to_phone: return False
 now=datetime.now().strftime("%Y-%m-%d %H:%M"); api_key=str(st.get("api_key","") or "").strip()
 status="SENT - Africa's Talking" if api_key else "TRIAL - Waiting for Africa's Talking Sign Up"
 data.setdefault("sms_log",[]).append({"time":now,"to":to_phone,"kind":kind,"message":msg,"status":status}); save_data(data)
 try: refresh_sms_log()
 except: pass
 if show_popup: messagebox.showinfo("SMS TRIAL - Not Sent Yet" if not api_key else "SMS SENT",f"To: {to_phone}\nKind: {kind}\n\n{msg}\n\nStatus: {status}")
 return True
def full_class(s):
 c=s.get("class","").strip(); st=s.get("stream","").strip(); return f"{c} - {st}" if st and st!="No Stream" else c
def staff_category_str(t): return f"{t.get('staff_type','Teaching')} - {t.get('role','')}"
def is_name_valid(n): return bool(n.strip()) and all(c.isalpha() or c.isspace() or c in "-'" for c in n)
def clean_phone(raw,label):
 code,length,must=COUNTRY_CODES.get(label,("+254",9,"7")); p=re.sub(r"\D","",raw or "")
 if len(p)==length+1 and p.startswith("0"): p=p[1:]
 cd=code.replace("+","")
 if p.startswith(cd) and len(p)==len(cd)+length: p=p[len(cd):]
 return code,p,length,must
def validate_phone(raw,label,field="Phone"):
 code,p,length,must=clean_phone(raw,label)
 if not p: messagebox.showwarning("Missing",f"Please enter {field}"); return None
 if not p.isdigit(): messagebox.showwarning("Invalid Phone",f"{field}: Only numbers"); return None
 if len(p)!=length: messagebox.showwarning("Invalid Phone",f"{field}: For {label} enter {length} digits. You entered {len(p)}"); return None
 if must and not p.startswith(must): messagebox.showwarning("Invalid Phone",f"{field}: For {label} must start with {must}"); return None
 return f"{code}{p}"
def validate_amount(s,field="Amount",max_v=1000000):
 try: v=float(s or 0)
 except: messagebox.showwarning("Invalid",f"{field}: Enter numbers only"); return None
 if v<0: messagebox.showwarning("Invalid",f"{field}: Cannot be negative"); return None
 if v>max_v: messagebox.showwarning("Limit",f"{field} cannot exceed KSh {max_v:,}"); return None
 return v
def in_period(ds,per):
 if per in ("All Time","All",""): return True
 try: d=datetime.strptime(str(ds)[:10],"%Y-%m-%d").date()
 except:
  try: d=datetime.strptime(str(ds)[:10],"%d/%m/%Y").date()
  except: return True
 t=datetime.now().date()
 if per=="Today": return d==t
 if per=="This Week": return d>=t-timedelta(days=t.weekday()) and d<=t
 if per=="This Month": return d.year==t.year and d.month==t.month
 if per.startswith("Year"):
  try: return d.year==int(per.split()[-1])
  except: return True
 return True
def is_late(ts):
 try: return ts[-5:]>LATE_TIME
 except: return False
def cbe_level(m):
 if m>=76: return "EE","4","Exceeding Expectations","Learner goes beyond expectations."
 if m>=51: return "ME","3","Meeting Expectations","Learner meets expectations."
 if m>=26: return "AE","2","Approaching Expectations","Needs more practice."
 return "BE","1","Below Expectations","Needs support."
def cbe_level_8(m):
 if m>=90: return "EE1","8","Exceptional"
 if m>=75: return "EE2","7","Very Good"
 if m>=58: return "ME1","6","Good"
 if m>=41: return "ME2","5","Fair"
 if m>=31: return "AE1","4","Needs Improvement"
 if m>=21: return "AE2","3","Below Average"
 if m>=11: return "BE1","2","Well Below Average"
 return "BE2","1","Minimal"
CBE_SUBJECTS={"PP1 / PP2":["Language Activities","Mathematical Activities","Environmental Activities","Creative Activities","Religious Activities"],"Lower Primary (Grade 1-3)":["English Activities","Kiswahili Activities","Mathematical Activities","Environmental Activities","Religious Education","Creative Activities","Indigenous Language"],"Upper Primary (Grade 4-6)":["English","Kiswahili","Mathematics","Science & Technology","Social Studies","Agriculture & Nutrition","Creative Arts","Religious Education (CRE/IRE/HRE)","Physical & Health Education"],"Junior Secondary (Grade 7-9)":["English","Kiswahili","Mathematics","Integrated Science","Social Studies","Pre-Technical Studies","Agriculture","Creative Arts & Sports","Religious Education (CRE/IRE/HRE)"]}
root=tk.Tk(); root.title("School Manager v3.0.3 CBE - Billy Savatia Mapesa | Kakamega, Kenya | SMS Trial Ready")
sw=root.winfo_screenwidth(); sh=root.winfo_screenheight()-70; root.geometry(f"{sw}x{sh}+0+0"); root.configure(bg="#f0f4f8")
style=ttk.Style(); style.theme_use("clam"); style.configure("TButton",padding=8,font=("Arial",10,"bold"),background="#1a73e8",foreground="white"); style.configure("TLabel",font=("Arial",10),background="#f0f4f8")
def _letters(P): return all(c.isalpha() or c.isspace() or c in "-'&" for c in P)
def _digits(P): return P=="" or P.isdigit()
def _alnum(P): return all(c.isalnum() or c.isspace() or c in "-/" for c in P)
def _text(P): return all(c.isalnum() or c.isspace() or c in "-'.,/" for c in P)
def _pin(P): return all(c.isalnum() for c in P)
letters_vcmd=(root.register(_letters),"%P"); digits_vcmd=(root.register(_digits),"%P"); alnum_vcmd=(root.register(_alnum),"%P"); text_vcmd=(root.register(_text),"%P"); pin_vcmd=(root.register(_pin),"%P")
def bind_enter_chain(ws,fn=None):
 for i,w in enumerate(ws):
  def h(idx=i):
   def hh(e):
    if idx+1<len(ws):
     try: ws[idx+1].focus_set()
     except: pass
     try: ws[idx+1].select_range(0,tk.END)
     except: pass
    else:
     if fn: fn()
    return "break"
   return hh
  try: w.bind("<Return>",h()); w.bind("<KP_Enter>",h())
  except: pass
def open_calendar(entry):
 top=tk.Toplevel(root); top.title("Pick Date - 1990 to 2036"); top.geometry("320x380"); top.transient(root); top.grab_set()
 yv=tk.IntVar(value=datetime.now().year); mv=tk.IntVar(value=datetime.now().month)
 tk.Label(top,text="Year - Scroll back to 1990 for old enrolment",font=("Arial",9,"bold")).pack(); ttk.Combobox(top,textvariable=yv,values=list(range(1990,2037)),state="readonly").pack(fill="x",padx=10)
 tk.Label(top,text="Month",font=("Arial",10,"bold")).pack(); ttk.Combobox(top,textvariable=mv,values=list(range(1,13)),state="readonly").pack(fill="x",padx=10)
 frm=tk.Frame(top); frm.pack(fill="both",expand=True,padx=10,pady=10)
 def draw():
  for w in frm.winfo_children(): w.destroy()
  y,m=yv.get(),mv.get(); tk.Label(frm,text=f"{calendar.month_name[m]} {y}",font=("Arial",12,"bold")).grid(row=0,column=0,columnspan=7)
  for i,d in enumerate(["Mo","Tu","We","Th","Fr","Sa","Su"]): tk.Label(frm,text=d,font=("Arial",9,"bold")).grid(row=1,column=i)
  cal=calendar.monthcalendar(y,m); r=2
  for wk in cal:
   for c,day in enumerate(wk):
    if day==0: continue
    tk.Button(frm,text=str(day),width=4,command=lambda dd=day: pick(dd)).grid(row=r,column=c,padx=2,pady=2)
   r+=1
 def pick(dd): entry.delete(0,tk.END); entry.insert(0,f"{dd:02d}/{mv.get():02d}/{yv.get()}"); top.destroy()
 yv.trace_add("write",lambda *a: draw()); mv.trace_add("write",lambda *a: draw()); draw(); tk.Button(top,text="Close",command=top.destroy).pack(pady=5)
def date_row(parent):
 row=tk.Frame(parent,bg="#f0f4f8"); row.pack(fill="x",pady=(0,5)); e=tk.Entry(row,width=22); e.pack(side="left",fill="x",expand=True); tk.Button(row,text="📅",command=lambda: open_calendar(e)).pack(side="left",padx=3); return e
def add_smart_search(entry,get_items,on_pick):
 pop=tk.Toplevel(root); pop.withdraw(); pop.overrideredirect(True); pop.attributes("-topmost",True); lb=tk.Listbox(pop,font=("Arial",11),height=6,width=40,bg="white",selectbackground="#1a73e8",selectforeground="white"); lb.pack(fill="both",expand=True)
 def show(e=None):
  q=entry.get().strip().lower()
  if len(q)<1: pop.withdraw(); return
  items=[x for x in get_items() if q in x.lower()][:8]
  if not items: pop.withdraw(); return
  lb.delete(0,tk.END)
  for it in items: lb.insert(tk.END,it)
  try: pop.geometry(f"{entry.winfo_width()}x130+{entry.winfo_rootx()}+{entry.winfo_rooty()+entry.winfo_height()}"); pop.deiconify()
  except: pass
 def pick(e=None):
  s=lb.curselection()
  if s: v=lb.get(s[0]); entry.delete(0,tk.END); entry.insert(0,v); pop.withdraw(); on_pick()
 entry.bind("<KeyRelease>",show); lb.bind("<Button-1>",pick); lb.bind("<Double-Button-1>",pick); entry.bind("<FocusOut>",lambda e: root.after(150,lambda: pop.withdraw()))
def add_right_click(tree,oe,od,ox=None,xl="Archive"):
 m=tk.Menu(root,tearoff=0); m.add_command(label="✏️  Edit This",command=oe); m.add_command(label="🗑️  Delete This",command=od)
 if ox: m.add_command(label=f"📦  {xl}",command=ox)
 m.add_separator(); m.add_command(label="❌  Close",command=m.unpost)
 def sm(e):
  try: iid=tree.identify_row(e.y)
  except: iid=None
  if iid: tree.selection_set(iid); tree.focus(iid); tree.event_generate("<<TreeviewSelect>>")
  try: m.tk_popup(e.x_root,e.y_root)
  finally: m.grab_release()
 tree.bind("<Button-3>",sm)
def bind_tree(tree,osel,odel):
 tree.bind("<<TreeviewSelect>>",osel); tree.bind("<Double-1>",lambda e: osel(e)); tree.bind("<Delete>",lambda e: odel()); tree.bind("<BackSpace>",lambda e: odel())
def make_scroll_left(tab,width=330):
 wrap=tk.Frame(tab,bg="#f0f4f8",width=width); wrap.pack(side="left",fill="y",padx=8,pady=8); wrap.pack_propagate(False)
 cv=tk.Canvas(wrap,bg="#f0f4f8",width=width-18,highlightthickness=0); vs=ttk.Scrollbar(wrap,orient="vertical",command=cv.yview); inner=tk.Frame(cv,bg="#f0f4f8",width=width-22); inner.bind("<Configure>",lambda e: cv.configure(scrollregion=cv.bbox("all"))); cv.create_window((0,0),window=inner,anchor="nw",width=width-22); cv.configure(yscrollcommand=vs.set); cv.pack(side="left",fill="both",expand=True); vs.pack(side="right",fill="y")
 def wh(e):
  try:
   if getattr(e,"delta",0): cv.yview_scroll(int(-1*(e.delta/120)),"units")
   elif getattr(e,"num",0)==4: cv.yview_scroll(-3,"units")
   elif getattr(e,"num",0)==5: cv.yview_scroll(3,"units")
  except: pass
  return "break"
 for w in [cv,inner,wrap]: w.bind("<MouseWheel>",wh); w.bind("<Button-4>",wh); w.bind("<Button-5>",wh); w.bind("<Enter>",lambda e: cv.bind_all("<MouseWheel>",wh)); w.bind("<Leave>",lambda e: cv.unbind_all("<MouseWheel>"))
 return wrap,inner,cv
def make_table(parent,cols):
 fr=tk.Frame(parent,bg="white"); fr.pack(fill="both",expand=True,padx=8,pady=8); tr=ttk.Treeview(fr,columns=cols,show="headings"); vs=ttk.Scrollbar(fr,orient="vertical",command=tr.yview); hs=ttk.Scrollbar(fr,orient="horizontal",command=tr.xview); tr.configure(yscrollcommand=vs.set,xscrollcommand=hs.set)
 for c in cols: tr.heading(c,text=c); tr.column(c,width=105,minwidth=90,stretch=True)
 tr.grid(row=0,column=0,sticky="nsew"); vs.grid(row=0,column=1,sticky="ns"); hs.grid(row=1,column=0,sticky="ew"); fr.grid_rowconfigure(0,weight=1); fr.grid_columnconfigure(0,weight=1); return tr
pf=tk.Frame(root,bg="#e8f0fe",height=32); pf.pack(side="bottom",fill="x",padx=10,pady=(0,5)); pl=tk.Label(pf,text="Ready - Click / Double-click / Right-click any row | Enter = Next",bg="#e8f0fe",font=("Arial",9,"bold")); pl.pack(side="left",padx=8); pb=ttk.Progressbar(pf,length=300,mode="determinate",maximum=100); pb.pack(side="left",fill="x",expand=True,padx=8,pady=5); pp=tk.Label(pf,text="",bg="#e8f0fe",font=("Arial",9,"bold"),width=6); pp.pack(side="left",padx=5)
def run_prog(txt,fn):
 pb["value"]=0
 def step(v=0):
  if v<=100: pb["value"]=v; pp.config(text=f"{v}%"); pl.config(text=f"{txt}... {v}%"); root.update_idletasks(); root.after(12,lambda: step(v+10))
  else: pl.config(text="Done! ✅"); pp.config(text="100%"); fn(); root.after(1200,lambda: (pl.config(text="Ready"),pp.config(text=""),pb.config(value=0)))
 step(0)
_left,_used=days_left_trial(); _trial_txt="Licensed Forever ✅" if lic_data.get("licensed") else f"TRIAL: {_left} days left of 30 days - Licence: billysavatia@gmail.com / 0707312143"
hd=tk.Frame(root,bg="#1a73e8",height=70); hd.pack(fill="x"); tk.Label(hd,text="🏫 SCHOOL MANAGEMENT SYSTEM v3.0.3 - CBE",font=("Arial",18,"bold"),bg="#1a73e8",fg="white").pack(pady=(8,0)); tk.Label(hd,text=f"Developed by Billy Savatia Mapesa | Kakamega, Kenya | (c) 2026 | {_trial_txt}",font=("Arial",10),bg="#1a73e8",fg="white").pack()
nb=ttk.Notebook(root); nb.pack(fill="both",expand=True,padx=10,pady=10)
def phone_row(p):
 r=tk.Frame(p,bg="#f0f4f8"); r.pack(fill="x",pady=(0,5)); v=tk.StringVar(value="Kenya +254"); cb=ttk.Combobox(r,textvariable=v,values=list(COUNTRY_CODES.keys()),state="readonly",width=15); cb.pack(side="left"); e=tk.Entry(r,width=18,validate="key",validatecommand=digits_vcmd); e.pack(side="left",fill="x",expand=True,padx=(5,0)); return v,e
def money_row(p,ml="Max: KSh 1,000,000"):
 r=tk.Frame(p,bg="#f0f4f8"); r.pack(fill="x",pady=(0,5)); tk.Label(r,text="KSh",bg="#f0f4f8",font=("Arial",10,"bold")).pack(side="left"); e=tk.Entry(r,width=22,validate="key",validatecommand=digits_vcmd); e.pack(side="left",fill="x",expand=True,padx=(5,0)); tk.Label(p,text=ml,bg="#f0f4f8",font=("Arial",8),fg="#d93025").pack(anchor="w"); return e
# ===== TAB1 LEARNERS =====
tab1=ttk.Frame(nb); nb.add(tab1,text="  👨‍🎓 Learners  ")
_,left1,_=make_scroll_left(tab1,330)
tk.Label(left1,text="Add / Edit Learner",font=("Arial",12,"bold"),bg="#f0f4f8").pack(anchor="w")
sms_var=tk.BooleanVar(value=data.get("sms_settings",{}).get("enabled",True))
def toggle_sms():
 data["sms_settings"]["enabled"]=sms_var.get(); save_data(data)
 try: sms_status_label.config(text="SMS: ON - Trial Mode" if sms_var.get() else "SMS: OFF")
 except: pass
sms_row=tk.Frame(left1,bg="#e8f0fe",relief="raised",bd=1); sms_row.pack(fill="x",pady=(0,5))
tk.Checkbutton(sms_row,text="📱 SMS Enabled (Trial - Africa's Talking)",variable=sms_var,command=toggle_sms,bg="#e8f0fe",font=("Arial",10,"bold")).pack(anchor="w",padx=5)
sms_status_label=tk.Label(sms_row,text="SMS: ON - Trial Mode" if sms_var.get() else "SMS: OFF",bg="#e8f0fe",font=("Arial",9,"bold"),fg="#188038"); sms_status_label.pack(anchor="w",padx=5)
entries={}; phone_vars={}
tk.Label(left1,text="Learner Name",bg="#f0f4f8").pack(anchor="w"); e=tk.Entry(left1,width=28,validate="key",validatecommand=letters_vcmd); e.pack(fill="x",pady=(0,5)); entries["name"]=e
tk.Label(left1,text="Class / Grade",bg="#f0f4f8",font=("Arial",10,"bold")).pack(anchor="w"); class_var=tk.StringVar(value="Grade 1"); class_cb=ttk.Combobox(left1,textvariable=class_var,values=CLASSES); class_cb.pack(fill="x",pady=(0,5))
tk.Label(left1,text="Stream (Yellow / East / A)",bg="#f0f4f8",font=("Arial",10,"bold"),fg="#1a73e8").pack(anchor="w"); stream_var=tk.StringVar(value="No Stream"); stream_cb=ttk.Combobox(left1,textvariable=stream_var,values=STREAMS); stream_cb.pack(fill="x",pady=(0,5))
tk.Label(left1,text="Boarding: Day Scholar / Boarder",bg="#f0f4f8",font=("Arial",10,"bold"),fg="#188038").pack(anchor="w"); board_var=tk.StringVar(value="Day Scholar"); board_cb=ttk.Combobox(left1,textvariable=board_var,values=BOARDING,state="readonly"); board_cb.pack(fill="x",pady=(0,5))
tk.Label(left1,text="Date Joined / Enrolled - Click 📅 (1990-2036)",bg="#f0f4f8",font=("Arial",10,"bold"),fg="#188038").pack(anchor="w"); date_joined_e=date_row(left1); date_joined_e.insert(0,datetime.now().strftime("%d/%m/%Y"))
tk.Label(left1,text="Old learner? Pick 2021, 2020, 2019... in calendar Year.",bg="#f0f4f8",font=("Arial",8),fg="#5f6368").pack(anchor="w",pady=(0,5))
fields=[("UPI","upi","digits"),("Parent 1 Name","parent1_name","letters"),("Parent 1 Phone","parent1_phone","phone"),("Parent 1 Village","parent1_village","letters"),("Parent 1 Ward","parent1_ward","letters"),("Parent 1 Landmark","parent1_landmark","text"),("Parent 2 Name","parent2_name","letters"),("Parent 2 Phone","parent2_phone","phone"),("Parent 2 Village","parent2_village","letters"),("Learner Village","village","letters"),("Landmark near Home","landmark","text"),("Pickup 1","pickup1","letters"),("Pickup 2","pickup2","letters")]
sel_stu=[None]; stu_per=tk.StringVar(value="All Time"); stu_class_f=tk.StringVar(value="All Classes"); stu_stream_f=tk.StringVar(value="All Streams"); stu_board_f=tk.StringVar(value="All - Day & Boarding"); stu_status_f=tk.StringVar(value="All Status")
time_label=tk.Label(left1,text="Last Check-In: -\nLast Check-Out: -",bg="#e8f0fe",font=("Arial",10,"bold"),fg="#1a73e8",justify="left",anchor="w"); time_label.pack(fill="x",pady=(0,5))
def clear_stu():
 for e in entries.values(): e.delete(0,tk.END)
 sel_stu[0]=None; class_var.set("Grade 1"); stream_var.set("No Stream"); board_var.set("Day Scholar"); date_joined_e.delete(0,tk.END); date_joined_e.insert(0,datetime.now().strftime("%d/%m/%Y")); time_label.config(text="Last Check-In: -\nLast Check-Out: -")
 try: entries["name"].focus_set()
 except: pass
def refresh_students():
 for i in tree1.get_children(): tree1.delete(i)
 q=search_entry.get().lower(); per=stu_per.get(); cf=stu_class_f.get(); sf=stu_stream_f.get(); bf=stu_board_f.get(); stf=stu_status_f.get()
 for idx,s in enumerate(data["students"]):
  if q and q not in str(s).lower() and q not in full_class(s).lower(): continue
  if not in_period(s.get("date_joined",s.get("created","")),per): continue
  if cf!="All Classes" and s.get("class","")!=cf: continue
  if sf!="All Streams" and s.get("stream","No Stream")!=sf: continue
  if bf!="All - Day & Boarding" and s.get("boarding","Day Scholar")!=bf: continue
  if stf!="All Status" and s.get("attendance","")!=stf: continue
  rep=f" [REPEAT x{s.get('repeat_count',0)}]" if s.get('repeat_count',0)>0 else ""
  bd="Day" if s.get("boarding","Day Scholar")=="Day Scholar" else "Board"
  in_t=str(s.get("check_in","") or ""); out_t=str(s.get("check_out","") or "")
  in_show=in_t[-5:] if len(in_t)>=5 and ":" in in_t else (in_t or "-")
  out_show=(out_t[:5]+" LATE" if len(out_t)>=5 else out_t) if "LATE" in out_t else (out_t[-5:] if len(out_t)>=5 and ":" in out_t else (out_t or "-"))
  tree1.insert("", "end", iid=str(idx), values=(s.get("name",""), full_class(s)+rep, bd, s.get("attendance","Not In") or "Not In", in_show, out_show, s.get("parent1_name",""), s.get("parent1_phone",""), s.get("date_joined",s.get("created",""))))
 try: report_student_cb["values"]=[f"{s.get('name','')} - {full_class(s)}" for s in data["students"]]
 except: pass
 try: refresh_bulk()
 except: pass
def save_student():
 def _do():
  name=entries["name"].get().strip()
  if not name: messagebox.showwarning("Missing","Enter Learner Name"); return
  if not is_name_valid(name): messagebox.showwarning("Invalid Name","Learner Name: Letters only."); return
  upi=entries["upi"].get().strip()
  if upi and (not upi.isdigit() or len(upi)>12): messagebox.showwarning("Invalid UPI","UPI: Digits only, max 12"); return
  p1=validate_phone(entries["parent1_phone"].get(),phone_vars["parent1_phone"].get(),"Parent 1 Phone")
  if p1 is None: return
  p2r=entries["parent2_phone"].get().strip(); p2=validate_phone(p2r,phone_vars["parent2_phone"].get(),"Parent 2 Phone") if p2r else ""
  if p2r and p2 is None: return
  dj=date_joined_e.get().strip() or datetime.now().strftime("%d/%m/%Y")
  s={"name":name,"class":class_var.get().strip(),"stream":stream_var.get().strip(),"boarding":board_var.get(),"date_joined":dj,"upi":upi,"parent1_name":entries["parent1_name"].get().strip(),"parent1_phone":p1,"parent1_village":entries["parent1_village"].get().strip(),"parent1_ward":entries["parent1_ward"].get().strip(),"parent1_landmark":entries["parent1_landmark"].get().strip(),"parent2_name":entries["parent2_name"].get().strip(),"parent2_phone":p2,"parent2_village":entries["parent2_village"].get().strip(),"village":entries["village"].get().strip(),"landmark":entries["landmark"].get().strip(),"pickup":[x for x in [entries["pickup1"].get().strip(),entries["pickup2"].get().strip()] if x],"repeat_count":0,"repeat_history":[],"created":datetime.now().strftime("%Y-%m-%d"),"attendance":"Not In","check_in":"","check_out":""}
  if sel_stu[0] is not None:
   old=data["students"][sel_stu[0]]; s["repeat_count"]=old.get("repeat_count",0); s["repeat_history"]=old.get("repeat_history",[]); s["created"]=old.get("created",s["created"]); s["attendance"]=old.get("attendance","Not In"); s["check_in"]=old.get("check_in",""); s["check_out"]=old.get("check_out",""); data["students"][sel_stu[0]]=s; messagebox.showinfo("Updated",f"{name} updated!\n{full_class(s)} | Joined: {dj}")
  else: data["students"].append(s); messagebox.showinfo("Saved",f"{name} saved!\n{full_class(s)} | Joined: {dj}")
  save_data(data); clear_stu(); refresh_students()
 run_prog("Saving learner",_do)
def on_sel_stu(e=None):
 sel=tree1.selection()
 if not sel: return
 idx=int(sel[0]); sel_stu[0]=idx; s=data["students"][idx]
 for k,ee in entries.items(): ee.delete(0,tk.END)
 def strip(ph):
  for code,_,_,_ in COUNTRY_CODES.values():
   if ph.startswith(code): return ph[len(code):]
  return ph
 entries["name"].insert(0,s.get("name","")); class_var.set(s.get("class","Grade 1")); stream_var.set(s.get("stream","No Stream")); board_var.set(s.get("boarding","Day Scholar")); date_joined_e.delete(0,tk.END); date_joined_e.insert(0,s.get("date_joined",s.get("created",""))); entries["upi"].insert(0,s.get("upi","")); entries["parent1_name"].insert(0,s.get("parent1_name","")); entries["parent1_phone"].insert(0,strip(s.get("parent1_phone",""))); entries["parent1_village"].insert(0,s.get("parent1_village","") or s.get("village","")); entries["parent1_ward"].insert(0,s.get("parent1_ward","")); entries["parent1_landmark"].insert(0,s.get("parent1_landmark","") or s.get("landmark","")); entries["parent2_name"].insert(0,s.get("parent2_name","")); entries["parent2_phone"].insert(0,strip(s.get("parent2_phone",""))); entries["parent2_village"].insert(0,s.get("parent2_village","")); entries["village"].insert(0,s.get("village","")); entries["landmark"].insert(0,s.get("landmark","")); pk=s.get("pickup",[])
 if len(pk)>0: entries["pickup1"].insert(0,pk[0])
 if len(pk)>1: entries["pickup2"].insert(0,pk[1])
 try: time_label.config(text=f"Last Check-In: {s.get('check_in','-') or '-'}\nLast Check-Out: {s.get('check_out','-') or '-'}\nStatus: {s.get('attendance','-')}\nJoined: {s.get('date_joined','-')}")
 except: pass
def archive_stu():
 sel=tree1.selection()
 if not sel: messagebox.showwarning("Select","Click a learner to Archive"); return
 idx=int(sel[0])
 if messagebox.askyesno("Archive",f"Move {data['students'][idx]['name']} to Archive?"):
  s=data["students"].pop(idx); s["archive_reason"]="Archived"; s["archived_date"]=datetime.now().strftime("%Y-%m-%d"); data["archived_students"].append(s); save_data(data); clear_stu(); refresh_students(); refresh_arch()
def delete_stu():
 sel=tree1.selection()
 if not sel: messagebox.showwarning("Select","Click a learner to Delete"); return
 idx=int(sel[0]); nm=data["students"][idx].get("name","")
 if messagebox.askyesno("DELETE?",f"DELETE {nm} FOREVER?"):
  data["students"].pop(idx); save_data(data); clear_stu(); refresh_students(); messagebox.showinfo("Deleted",f"{nm} deleted.")
def check_in_selected():
 sel=tree1.selection()
 if not sel: messagebox.showwarning("Select","Click a learner to Check-In"); return
 idx=int(sel[0]); s=data["students"][idx]; s["attendance"]="In"; s["check_in"]=datetime.now().strftime("%Y-%m-%d %H:%M"); s["check_out"]=""; save_data(data); refresh_students()
 sent=send_sms(s.get("parent1_phone",""),f"Hello {s.get('parent1_name','Parent')}, your child {s['name']} ({full_class(s)}) arrived at school safely at {s['check_in'][-5:]}. - Kakamega School","Check-In",show_popup=False)
 messagebox.showinfo("Checked In + SMS" if sent else "Checked In",f"{s['name']} CHECKED IN at {s['check_in']}")
def check_out_selected(late=False):
 sel=tree1.selection()
 if not sel: messagebox.showwarning("Select","Click a learner to Check-Out"); return
 idx=int(sel[0]); s=data["students"][idx]
 if s.get("boarding")=="Boarder": messagebox.showinfo("Boarder",f"{s['name']} is a BOARDER - stays in school."); return
 s["attendance"]="Out"; s["check_out"]=datetime.now().strftime("%Y-%m-%d %H:%M") + (" (LATE - Morning)" if late else ""); save_data(data); refresh_students()
 send_sms(s.get("parent1_phone",""),f"Hello {s.get('parent1_name','Parent')}, your child {s['name']} has been picked up at {s['check_out'][:16]}. Thank you. - Kakamega School","Check-Out",show_popup=False); messagebox.showinfo("Checked Out + SMS",f"{s['name']} CHECKED OUT at {s['check_out']}")
def check_in_all():
 n=0
 for s in data["students"]:
  if stu_class_f.get()!="All Classes" and s.get("class")!=stu_class_f.get(): continue
  if s.get("attendance")!="In": s["attendance"]="In"; s["check_in"]=datetime.now().strftime("%Y-%m-%d %H:%M"); s["check_out"]=""; n+=1
  send_sms(s.get("parent1_phone",""),f"Hello, your child {s['name']} arrived at school at {s['check_in'][-5:]}. - Kakamega School","Check-In",show_popup=False)
 save_data(data); refresh_students(); messagebox.showinfo("Check-In All + SMS",f"{n} learners CHECKED IN.")
def check_out_all():
 n=0
 for s in data["students"]:
  if s.get("boarding")=="Boarder": continue
  if stu_class_f.get()!="All Classes" and s.get("class")!=stu_class_f.get(): continue
  if s.get("attendance")=="In": s["attendance"]="Out"; s["check_out"]=datetime.now().strftime("%Y-%m-%d %H:%M"); n+=1; send_sms(s.get("parent1_phone",""),f"Hello, your child {s['name']} has been picked up at {s['check_out'][-5:]}. Thank you.","Check-Out",show_popup=False)
 save_data(data); refresh_students(); messagebox.showinfo("Check-Out All + SMS",f"{n} day scholars CHECKED OUT.")
def mark_absent():
 sel=tree1.selection()
 if not sel: messagebox.showwarning("Select","Click a learner to Mark Absent"); return
 idx=int(sel[0]); s=data["students"][idx]; s["attendance"]="Absent"; s["check_in"]=""; s["check_out"]=""; save_data(data); refresh_students(); messagebox.showinfo("Absent",f"{s['name']} marked ABSENT.")
def show_not_picked():
 lst=[s for s in data["students"] if s.get("boarding")=="Day Scholar" and s.get("attendance")=="In"]
 for s in lst:
  s["attendance"]="Not Picked"; send_sms(s.get("parent1_phone",""),f"⚠️ URGENT: Hello {s.get('parent1_name','Parent')}, your child {s['name']} ({full_class(s)}) has NOT been picked up yet at {datetime.now().strftime('%H:%M')}. Please come. - Kakamega School","Not Picked",show_popup=False)
 if lst: save_data(data); refresh_students()
 messagebox.showinfo("NOT PICKED + SMS",f"{len(lst)} day scholars NOT PICKED.")
topb=tk.Frame(left1,bg="#e8f0fe",relief="raised",bd=1); topb.pack(fill="x",pady=(0,10))
tk.Button(topb,text="💾  SAVE LEARNER",bg="#1a73e8",fg="white",font=("Arial",11,"bold"),command=save_student).pack(fill="x",padx=5,pady=(5,2))
tk.Button(topb,text="✅ CHECK-IN Selected + 📱 SMS",bg="#188038",fg="white",font=("Arial",10,"bold"),command=check_in_selected).pack(fill="x",padx=5,pady=2)
tk.Button(topb,text="🚪 CHECK-OUT Selected + 📱 SMS",bg="#f9ab00",font=("Arial",10,"bold"),command=lambda: check_out_selected(False)).pack(fill="x",padx=5,pady=2)
tk.Button(topb,text="🌅 CHECK-OUT (Late - Morning) + 📱 SMS",bg="#e37400",fg="white",font=("Arial",10,"bold"),command=lambda: check_out_selected(True)).pack(fill="x",padx=5,pady=2)
tk.Button(topb,text="❌ MARK ABSENT",bg="#5f6368",fg="white",font=("Arial",10,"bold"),command=mark_absent).pack(fill="x",padx=5,pady=2)
tk.Button(topb,text="📦 ARCHIVE",bg="#f9ab00",font=("Arial",10,"bold"),command=archive_stu).pack(fill="x",padx=5,pady=2)
tk.Button(topb,text="🗑️ DELETE",bg="#d93025",fg="white",font=("Arial",10,"bold"),command=delete_stu).pack(fill="x",padx=5,pady=2)
tk.Button(topb,text="Clear Form",bg="#dadce0",command=clear_stu).pack(fill="x",padx=5,pady=(2,5))
for label,key,typ in fields:
 tk.Label(left1,text=label,bg="#f0f4f8").pack(anchor="w")
 if typ=="phone": var,e=phone_row(left1); phone_vars[key]=var; entries[key]=e
 else: vc={"letters":letters_vcmd,"digits":digits_vcmd,"alnum":alnum_vcmd,"text":text_vcmd}.get(typ,text_vcmd); e=tk.Entry(left1,width=28,validate="key",validatecommand=vc); e.pack(fill="x",pady=(0,5)); entries[key]=e
bind_enter_chain([entries["name"],class_cb,stream_cb,board_cb]+[entries[k] for k in ["upi","parent1_name","parent1_phone","parent1_village","parent1_ward","parent1_landmark","parent2_name","parent2_phone","parent2_village","village","landmark","pickup1","pickup2"]],save_student)
right1=tk.Frame(tab1,bg="white"); right1.pack(side="right",fill="both",expand=True,padx=(0,10),pady=10)
tk.Label(right1,text="🔍 Search + Filter | Learner Check-In/Out + 📱 SMS Trial",bg="white",font=("Arial",9,"bold")).pack(anchor="w",padx=8,pady=(8,2))
srow=tk.Frame(right1,bg="white"); srow.pack(fill="x",padx=8); search_entry=tk.Entry(srow,font=("Arial",11)); search_entry.pack(side="left",fill="x",expand=True); tk.Button(srow,text="🔍 SEARCH",bg="#1a73e8",fg="white",font=("Arial",10,"bold"),command=refresh_students).pack(side="left",padx=(5,0))
frow=tk.Frame(right1,bg="white"); frow.pack(fill="x",padx=8,pady=4)
tk.Label(frow,text="Class:",bg="white").pack(side="left"); ttk.Combobox(frow,textvariable=stu_class_f,values=["All Classes"]+CLASSES,state="readonly",width=11).pack(side="left",padx=2)
tk.Label(frow,text="Stream:",bg="white").pack(side="left"); ttk.Combobox(frow,textvariable=stu_stream_f,values=["All Streams"]+STREAMS,state="readonly",width=11).pack(side="left",padx=2)
tk.Label(frow,text="Day/Board:",bg="white").pack(side="left"); ttk.Combobox(frow,textvariable=stu_board_f,values=["All - Day & Boarding","Day Scholar","Boarder"],state="readonly",width=14).pack(side="left",padx=2)
tk.Label(frow,text="Status:",bg="white").pack(side="left"); ttk.Combobox(frow,textvariable=stu_status_f,values=["All Status","In","Out","Not Picked","Absent","Not In"],state="readonly",width=10).pack(side="left",padx=2)
for vv in [stu_class_f,stu_stream_f,stu_board_f,stu_status_f,stu_per]: vv.trace_add("write",lambda *a: refresh_students())
add_smart_search(search_entry,lambda: [f"{s.get('name','')} - {full_class(s)}" for s in data["students"]],refresh_students)
arow=tk.Frame(right1,bg="white"); arow.pack(fill="x",padx=8,pady=2)
tk.Button(arow,text="✅ CHECK-IN ALL + SMS",bg="#188038",fg="white",font=("Arial",10,"bold"),command=check_in_all).pack(side="left",padx=2)
tk.Button(arow,text="🚪 CHECK-OUT ALL + SMS",bg="#f9ab00",font=("Arial",10,"bold"),command=check_out_all).pack(side="left",padx=2)
tk.Button(arow,text="⚠️ SHOW NOT PICKED + 📱 SMS",bg="#d93025",fg="white",font=("Arial",10,"bold"),command=show_not_picked).pack(side="left",padx=2)
tree1=make_table(right1,("Name","Class + Stream","Day/Board","Status","In Time","Out Time","Parent","Parent Phone","Date Joined")); bind_tree(tree1,on_sel_stu,delete_stu); add_right_click(tree1,on_sel_stu,delete_stu,archive_stu,"Archive Learner")
# ===== TAB2 STAFF =====
tab2=ttk.Frame(nb); nb.add(tab2,text="  👩‍🏫 Staff & Payroll  ")
_,left2,_=make_scroll_left(tab2,330)
tk.Label(left2,text="Add / Edit Staff - Detailed",font=("Arial",12,"bold"),bg="#f0f4f8").pack(anchor="w")
t_entries={}; t_phone=[None]; st_type=tk.StringVar(value="Teaching"); gender=tk.StringVar(value="Female"); id_type=tk.StringVar(value="National ID"); sel_staff=[None]; sid_label=tk.StringVar(value="Auto: STF-001")
def next_sid():
 ns=[]
 for t in data["teachers"]:
  sid=str(t.get("staff_id",""))
  if sid.startswith("STF-"):
   try: ns.append(int(sid.replace("STF-","")))
   except: pass
 return f"STF-{max(ns,default=0)+1:03d}"
staff_time_label=tk.Label(left2,text="Staff Last Check-In: -\nStaff Last Check-Out: -\nLate? -",bg="#e8f0fe",font=("Arial",10,"bold"),fg="#d93025",justify="left",anchor="w"); staff_time_label.pack(fill="x",pady=(0,5))
tk.Label(left2,text="⏰ LATE RULE: Check-In after 07:30 = LATE",bg="#fdecea",font=("Arial",11,"bold"),fg="#d93025").pack(fill="x",pady=(0,5))
tk.Label(left2,text="Staff ID (Auto)",bg="#f0f4f8",font=("Arial",10,"bold")).pack(anchor="w"); tk.Label(left2,textvariable=sid_label,bg="#e8f0fe",font=("Arial",11,"bold"),fg="#1a73e8").pack(anchor="w",fill="x")
tk.Label(left2,text="Staff Type",bg="#f0f4f8").pack(anchor="w"); st_cb=ttk.Combobox(left2,textvariable=st_type,values=["Teaching","Non-Teaching"],state="readonly"); st_cb.pack(fill="x",pady=(0,5))
tk.Label(left2,text="Full Name",bg="#f0f4f8").pack(anchor="w"); e=tk.Entry(left2,width=28,validate="key",validatecommand=letters_vcmd); e.pack(fill="x",pady=(0,5)); t_entries["name"]=e
tk.Label(left2,text="Gender",bg="#f0f4f8").pack(anchor="w"); g_cb=ttk.Combobox(left2,textvariable=gender,values=["Female","Male","Other"],state="readonly"); g_cb.pack(fill="x",pady=(0,5))
tk.Label(left2,text="Date of Birth - Click 📅 (1990-2036)",bg="#f0f4f8").pack(anchor="w"); t_entries["dob"]=date_row(left2)
tk.Label(left2,text="ID Type",bg="#f0f4f8",font=("Arial",10,"bold")).pack(anchor="w"); id_cb=ttk.Combobox(left2,textvariable=id_type,values=["National ID","Driving Licence","Passport"],state="readonly"); id_cb.pack(fill="x",pady=(0,5))
tk.Label(left2,text="ID Number",bg="#f0f4f8",font=("Arial",10,"bold")).pack(anchor="w"); e=tk.Entry(left2,width=28,validate="key",validatecommand=pin_vcmd); e.pack(fill="x",pady=(0,5)); t_entries["id_number"]=e
tk.Label(left2,text="Village / Estate",bg="#f0f4f8").pack(anchor="w"); e=tk.Entry(left2,width=28,validate="key",validatecommand=letters_vcmd); e.pack(fill="x",pady=(0,5)); t_entries["village"]=e
tk.Label(left2,text="Role",bg="#f0f4f8").pack(anchor="w"); e=tk.Entry(left2,width=28,validate="key",validatecommand=letters_vcmd); e.pack(fill="x",pady=(0,5)); t_entries["role"]=e
tk.Label(left2,text="Date Joined - Click 📅 (1990-2036) - Old staff pick 2019...",bg="#f0f4f8").pack(anchor="w"); t_entries["date_joined"]=date_row(left2)
tk.Label(left2,text="Phone",bg="#f0f4f8").pack(anchor="w"); var,e=phone_row(left2); t_phone[0]=var; t_entries["phone"]=e
tk.Label(left2,text="--- BIOMETRIC (OPTIONAL) ---",bg="#f0f4f8",font=("Arial",10,"bold"),fg="#1a73e8").pack(anchor="w",pady=(8,2))
tk.Label(left2,text="Fingerprint / Biometric ID (Optional)",bg="#f0f4f8",font=("Arial",9)).pack(anchor="w"); e=tk.Entry(left2,width=28,validate="key",validatecommand=pin_vcmd); e.pack(fill="x",pady=(0,5)); t_entries["bio_id"]=e
tk.Label(left2,text="--- STATUTORY ---",bg="#f0f4f8",font=("Arial",10,"bold"),fg="#1a73e8").pack(anchor="w",pady=(8,2))
for lbl,key in [("KRA PIN","kra_pin"),("NSSF No","nssf_no"),("SHA / SHIF No","sha_no")]:
 tk.Label(left2,text=lbl,bg="#f0f4f8").pack(anchor="w"); e=tk.Entry(left2,width=28,validate="key",validatecommand=pin_vcmd); e.pack(fill="x",pady=(0,5)); t_entries[key]=e
tk.Label(left2,text="--- BANK ---",bg="#f0f4f8",font=("Arial",10,"bold"),fg="#1a73e8").pack(anchor="w",pady=(8,2))
for lbl,key,vc in [("Bank","bank",letters_vcmd),("Bank Branch","bank_branch",letters_vcmd),("Account No","account",digits_vcmd)]:
 tk.Label(left2,text=lbl,bg="#f0f4f8").pack(anchor="w"); e=tk.Entry(left2,width=28,validate="key",validatecommand=vc); e.pack(fill="x",pady=(0,5)); t_entries[key]=e
tk.Label(left2,text="--- PAYROLL (KSh) ---",bg="#f0f4f8",font=("Arial",10,"bold"),fg="#188038").pack(anchor="w",pady=(8,2))
for lbl,key,ml in [("Gross Salary","gross","Max: KSh 1,000,000"),("KRA Deduction","kra","Max: KSh 350,000"),("NSSF Deduction","nssf","Max: KSh 4,320"),("SHA Deduction","sha","Max: KSh 50,000"),("Other Deduction","other","Max: KSh 100,000")]:
 tk.Label(left2,text=lbl,bg="#f0f4f8").pack(anchor="w"); t_entries[key]=money_row(left2,ml)
def refresh_teachers():
 for i in tree2.get_children(): tree2.delete(i)
 q=teacher_search.get().lower().strip(); filt=teacher_filter.get(); tot=0
 for idx,t in enumerate(data["teachers"]):
  if filt!="All Staff" and t.get("staff_type","Teaching")!=filt: continue
  blob=f"{t.get('name','')} {t.get('staff_id','')} {t.get('id_number','')} {t.get('kra_pin','')} {t.get('bio_id','')} {t.get('role','')} {t.get('phone','')}".lower()
  if q and q not in blob: continue
  try: net=float(t.get("gross",0))-float(t.get("kra",0))-float(t.get("nssf",0))-float(t.get("sha",0))-float(t.get("other",0))
  except: net=0
  tot+=net
  in_t=str(t.get("check_in","") or ""); out_t=str(t.get("check_out","") or "")
  in_show=in_t[-5:] if len(in_t)>=5 and ":" in in_t else (in_t or "-")
  out_show=out_t[-5:] if len(out_t)>=5 and ":" in out_t else (out_t or "-")
  late_flag="⚠️ LATE" if t.get("late_msg") else ("On Time" if t.get("attendance")=="In" else "-")
  tree2.insert("", "end", iid=str(idx), values=(t.get("staff_id",""),t.get("name",""),t.get("attendance","Not In"),in_show,out_show,late_flag,t.get("role",""),f"KSh {net:,.0f}"))
 payroll_label.config(text=f"Total Payroll: KSh {tot:,.0f} | Late Today: {sum(1 for t in data['teachers'] if t.get('late_msg'))}"); sid_label.set(f"Auto: {next_sid()}" if sel_staff[0] is None else f"Editing: {data['teachers'][sel_staff[0]].get('staff_id','')}")
def clear_staff():
 for e in t_entries.values(): e.delete(0,tk.END)
 sel_staff[0]=None; st_type.set("Teaching"); gender.set("Female"); id_type.set("National ID"); sid_label.set(f"Auto: {next_sid()}"); staff_time_label.config(text="Staff Last Check-In: -\nStaff Last Check-Out: -\nLate? -")
 try: t_entries["name"].focus_set()
 except: pass
def save_teacher():
 def _do():
  name=t_entries["name"].get().strip()
  if not name: messagebox.showwarning("Missing","Enter staff name"); return
  if not is_name_valid(name): messagebox.showwarning("Invalid Name","Staff Name: Letters only."); return
  idn=t_entries["id_number"].get().strip()
  if not idn: messagebox.showwarning("Missing","Enter ID Number"); return
  ph=validate_phone(t_entries["phone"].get(),t_phone[0].get(),"Staff Phone")
  if ph is None: return
  gross=validate_amount(t_entries["gross"].get(),"Gross Salary",1000000)
  if gross is None: return
  kra=validate_amount(t_entries["kra"].get(),"KRA",350000)
  if kra is None: return
  nssf=validate_amount(t_entries["nssf"].get(),"NSSF",4320)
  if nssf is None: return
  sha=validate_amount(t_entries["sha"].get(),"SHA",50000)
  if sha is None: return
  other=validate_amount(t_entries["other"].get(),"Other",100000)
  if other is None: return
  if kra+nssf+sha+other>gross: messagebox.showwarning("Too High","Deductions > Gross"); return
  sid=data["teachers"][sel_staff[0]].get("staff_id",next_sid()) if sel_staff[0] is not None else next_sid()
  t={"staff_id":sid,"name":name,"staff_type":st_type.get(),"gender":gender.get(),"dob":t_entries["dob"].get().strip(),"id_type":id_type.get(),"id_number":idn,"village":t_entries["village"].get().strip(),"role":t_entries["role"].get().strip(),"date_joined":t_entries["date_joined"].get().strip(),"phone":ph,"bio_id":t_entries["bio_id"].get().strip(),"kra_pin":t_entries["kra_pin"].get().strip().upper(),"nssf_no":t_entries["nssf_no"].get().strip().upper(),"sha_no":t_entries["sha_no"].get().strip().upper(),"bank":t_entries["bank"].get().strip(),"bank_branch":t_entries["bank_branch"].get().strip(),"account":t_entries["account"].get().strip(),"gross":gross,"kra":kra,"nssf":nssf,"sha":sha,"other":other,"net":gross-kra-nssf-sha-other,"created":datetime.now().strftime("%Y-%m-%d"),"attendance":"Not In","check_in":"","check_out":"","late_msg":""}
  if sel_staff[0] is not None:
   old=data["teachers"][sel_staff[0]]; t["attendance"]=old.get("attendance","Not In"); t["check_in"]=old.get("check_in",""); t["check_out"]=old.get("check_out",""); t["late_msg"]=old.get("late_msg",""); data["teachers"][sel_staff[0]]=t; messagebox.showinfo("Updated",f"{name} ({sid}) updated!")
  else: data["teachers"].append(t); messagebox.showinfo("Saved",f"{name} ({sid}) saved!\nNet: KSh {t['net']:,.0f}")
  save_data(data); clear_staff(); refresh_teachers()
 run_prog("Saving staff",_do)
def on_sel_staff(e=None):
 sel=tree2.selection()
 if not sel: return
 idx=int(sel[0]); sel_staff[0]=idx; t=data["teachers"][idx]
 for e in t_entries.values(): e.delete(0,tk.END)
 def strip(ph):
  for code,_,_,_ in COUNTRY_CODES.values():
   if ph.startswith(code): return ph[len(code):]
  return ph
 sid_label.set(f"Editing: {t.get('staff_id','')}"); st_type.set(t.get("staff_type","Teaching")); gender.set(t.get("gender","Female")); id_type.set(t.get("id_type","National ID"))
 for k in t_entries:
  if k in ["gross","kra","nssf","sha","other"]: t_entries[k].insert(0,str(int(float(t.get(k,0)))))
  elif k=="phone": t_entries[k].insert(0,strip(t.get(k,"")))
  else: t_entries[k].insert(0,t.get(k,""))
 try: staff_time_label.config(text=f"Staff Last Check-In: {t.get('check_in','-') or '-'}\nStaff Last Check-Out: {t.get('check_out','-') or '-'}\nLate? {t.get('late_msg','-') or 'On Time'}")
 except: pass
def delete_staff():
 sel=tree2.selection()
 if not sel: messagebox.showwarning("Select","Click staff to Delete"); return
 idx=int(sel[0]); nm=data["teachers"][idx].get("name","")
 if messagebox.askyesno("DELETE?",f"DELETE {nm}?"):
  data["teachers"].pop(idx); save_data(data); clear_staff(); refresh_teachers(); messagebox.showinfo("Deleted",f"{nm} deleted.")
def staff_check_in():
 sel=tree2.selection()
 if not sel: messagebox.showwarning("Select","Click a staff to Check-In"); return
 idx=int(sel[0]); t=data["teachers"][idx]; now=datetime.now().strftime("%Y-%m-%d %H:%M"); t["attendance"]="In"; t["check_in"]=now; t["check_out"]=""
 if is_late(now):
  t["late_msg"]=f"LATE - {t['name']} at {now[-5:]} expected {LATE_TIME}"; send_sms(t.get("phone",""),f"Hello {t['name']}, you checked in LATE at {now[-5:]}, expected {LATE_TIME}. Please report to Headteacher.","Staff Late",show_popup=False); save_data(data); refresh_teachers(); messagebox.showwarning("LATE",f"⚠️ {t['name']} is LATE!\nChecked In: {now}\nExpected: {LATE_TIME}")
 else: t["late_msg"]=""; save_data(data); refresh_teachers(); messagebox.showinfo("Checked In - On Time",f"✅ {t['name']} CHECKED IN at {now}")
def staff_check_out():
 sel=tree2.selection()
 if not sel: messagebox.showwarning("Select","Click a staff to Check-Out"); return
 idx=int(sel[0]); t=data["teachers"][idx]; now=datetime.now().strftime("%Y-%m-%d %H:%M"); t["attendance"]="Out"; t["check_out"]=now; save_data(data); refresh_teachers(); messagebox.showinfo("Checked Out",f"{t['name']} CHECKED OUT at {now}")
def staff_check_in_all():
 n=0; late_n=0
 for t in data["teachers"]:
  if t.get("attendance")!="In":
   now=datetime.now().strftime("%Y-%m-%d %H:%M"); t["attendance"]="In"; t["check_in"]=now; t["check_out"]=""
   if is_late(now): t["late_msg"]=f"LATE - {t['name']} at {now[-5:]}"; late_n+=1
   else: t["late_msg"]=""
   n+=1
 save_data(data); refresh_teachers(); messagebox.showinfo("Check-In All Staff",f"{n} staff CHECKED IN.\nLate: {late_n}")
def staff_check_out_all():
 n=0
 for t in data["teachers"]:
  if t.get("attendance")=="In": t["attendance"]="Out"; t["check_out"]=datetime.now().strftime("%Y-%m-%d %H:%M"); n+=1
 save_data(data); refresh_teachers(); messagebox.showinfo("Check-Out All",f"{n} staff CHECKED OUT.")
def show_late_staff():
 late=[t for t in data["teachers"] if t.get("late_msg")]
 if not late: messagebox.showinfo("No Late Staff","✅ No staff late today."); return
 messagebox.showwarning("LATE STAFF",f"{len(late)} staff LATE today:\n"+"\n".join([f"- {t['name']} - {t.get('check_in','')}" for t in late]))
tk.Button(left2,text="💾 SAVE STAFF",bg="#1a73e8",fg="white",font=("Arial",11,"bold"),command=save_teacher).pack(fill="x",pady=8)
tk.Button(left2,text="✅ CHECK-IN Selected Staff",bg="#188038",fg="white",font=("Arial",10,"bold"),command=staff_check_in).pack(fill="x",pady=2)
tk.Button(left2,text="🚪 CHECK-OUT Selected Staff",bg="#f9ab00",font=("Arial",10,"bold"),command=staff_check_out).pack(fill="x",pady=2)
tk.Button(left2,text="⚠️ SHOW LATE TODAY",bg="#d93025",fg="white",font=("Arial",10,"bold"),command=show_late_staff).pack(fill="x",pady=2)
tk.Button(left2,text="🗑️ DELETE STAFF",bg="#d93025",fg="white",font=("Arial",10,"bold"),command=delete_staff).pack(fill="x",pady=4)
tk.Button(left2,text="Clear Form",bg="#dadce0",command=clear_staff).pack(fill="x",pady=2)
payroll_label=tk.Label(left2,text="Total Payroll: KSh 0",font=("Arial",11,"bold"),bg="#f0f4f8",fg="#188038"); payroll_label.pack(pady=(8,0))
bind_enter_chain([st_cb,t_entries["name"],g_cb,t_entries["dob"],id_cb,t_entries["id_number"],t_entries["village"],t_entries["role"],t_entries["date_joined"],t_entries["phone"],t_entries["bio_id"],t_entries["kra_pin"],t_entries["nssf_no"],t_entries["sha_no"],t_entries["bank"],t_entries["bank_branch"],t_entries["account"],t_entries["gross"],t_entries["kra"],t_entries["nssf"],t_entries["sha"],t_entries["other"]],save_teacher)
right2=tk.Frame(tab2,bg="white"); right2.pack(side="right",fill="both",expand=True,padx=(0,10),pady=10)
tk.Label(right2,text="🔍 Search Staff | Staff Check-In/Out + Late 07:30 + SMS",bg="white",font=("Arial",9,"bold")).pack(anchor="w",padx=8,pady=(8,2))
tr2=tk.Frame(right2,bg="white"); tr2.pack(fill="x",padx=8); teacher_search=tk.Entry(tr2,font=("Arial",11)); teacher_search.pack(side="left",fill="x",expand=True); tk.Button(tr2,text="🔍 SEARCH",bg="#1a73e8",fg="white",font=("Arial",10,"bold"),command=refresh_teachers).pack(side="left",padx=(5,0)); add_smart_search(teacher_search,lambda: [f"{t.get('name','')} - {t.get('staff_id','')}" for t in data["teachers"]],refresh_teachers)
tf=tk.Frame(right2,bg="white"); tf.pack(fill="x",padx=8,pady=5); tk.Label(tf,text="Show:",bg="white").pack(side="left"); teacher_filter=tk.StringVar(value="All Staff"); fcb=ttk.Combobox(tf,textvariable=teacher_filter,values=["All Staff","Teaching","Non-Teaching"],state="readonly",width=18); fcb.pack(side="left",padx=5); fcb.bind("<<ComboboxSelected>>",lambda e: refresh_teachers())
ar2=tk.Frame(right2,bg="white"); ar2.pack(fill="x",padx=8,pady=2)
tk.Button(ar2,text="✅ CHECK-IN ALL STAFF",bg="#188038",fg="white",font=("Arial",10,"bold"),command=staff_check_in_all).pack(side="left",padx=2)
tk.Button(ar2,text="🚪 CHECK-OUT ALL STAFF",bg="#f9ab00",font=("Arial",10,"bold"),command=staff_check_out_all).pack(side="left",padx=2)
tk.Button(ar2,text="⚠️ SHOW LATE",bg="#d93025",fg="white",font=("Arial",10,"bold"),command=show_late_staff).pack(side="left",padx=2)
tree2=make_table(right2,("Staff ID","Name","Status","In Time","Out Time","Late?","Role","Net Pay")); bind_tree(tree2,on_sel_staff,delete_staff); add_right_click(tree2,on_sel_staff,delete_staff,None)
# ===== TAB3 VISITORS =====
tab3=ttk.Frame(nb); nb.add(tab3,text="  🚪 Visitors  ")
_,left3,_=make_scroll_left(tab3,330)
tk.Label(left3,text="Log Visitor",font=("Arial",12,"bold"),bg="#f0f4f8").pack(anchor="w")
v_entries={}; v_phone=[None]; sel_vis=[None]
for label,key,typ in [("Visitor Name","name","letters"),("Phone","phone","phone"),("Purpose","purpose","letters"),("Person to See","person","letters"),("Vehicle / Plate","vehicle","alnum")]:
 tk.Label(left3,text=label,bg="#f0f4f8").pack(anchor="w")
 if typ=="phone": var,e=phone_row(left3); v_phone[0]=var; v_entries[key]=e
 else: vc=letters_vcmd if typ=="letters" else alnum_vcmd; e=tk.Entry(left3,width=28,validate="key",validatecommand=vc); e.pack(fill="x",pady=(0,5)); v_entries[key]=e
def refresh_vis():
 for i in tree3.get_children(): tree3.delete(i)
 q=vis_search.get().lower().strip()
 for idx,v in enumerate(data["visitors"]):
  blob=f"{v.get('name','')} {v.get('phone','')} {v.get('purpose','')} {v.get('person','')} {v.get('vehicle','')}".lower()
  if q and q not in blob: continue
  tree3.insert("", "end", iid=str(idx), values=(v.get("name",""),v.get("purpose",""),v.get("person",""),v.get("vehicle",""),v.get("time_in",""),v.get("time_out","") or "Still In"))
 vis_count.config(text=f"Showing {len(tree3.get_children())} of {len(data['visitors'])}")
def clear_vis():
 for e in v_entries.values(): e.delete(0,tk.END)
 sel_vis[0]=None
 try: v_entries["name"].focus_set()
 except: pass
def save_vis():
 def _do():
  name=v_entries["name"].get().strip()
  if not name: messagebox.showwarning("Missing","Enter visitor name"); return
  ph=validate_phone(v_entries["phone"].get(),v_phone[0].get(),"Visitor Phone")
  if ph is None: return
  if sel_vis[0] is not None:
   v=data["visitors"][sel_vis[0]]; v.update({"name":name,"phone":ph,"purpose":v_entries["purpose"].get(),"person":v_entries["person"].get(),"vehicle":v_entries["vehicle"].get().upper()}); save_data(data); refresh_vis(); clear_vis(); messagebox.showinfo("Updated",f"{name} updated!"); return
  v={"name":name,"phone":ph,"purpose":v_entries["purpose"].get(),"person":v_entries["person"].get(),"vehicle":v_entries["vehicle"].get().upper(),"time_in":datetime.now().strftime("%Y-%m-%d %H:%M"),"time_out":""}; data["visitors"].append(v); save_data(data); refresh_vis(); clear_vis(); messagebox.showinfo("Logged",f"{v['name']} logged IN")
 run_prog("Logging visitor",_do)
def on_sel_vis(e=None):
 sel=tree3.selection()
 if not sel: return
 idx=int(sel[0]); sel_vis[0]=idx; v=data["visitors"][idx]
 for e in v_entries.values(): e.delete(0,tk.END)
 def strip(ph):
  for code,_,_,_ in COUNTRY_CODES.values():
   if ph.startswith(code): return ph[len(code):]
  return ph
 v_entries["name"].insert(0,v.get("name","")); v_entries["phone"].insert(0,strip(v.get("phone",""))); v_entries["purpose"].insert(0,v.get("purpose","")); v_entries["person"].insert(0,v.get("person","")); v_entries["vehicle"].insert(0,v.get("vehicle",""))
def checkout_vis():
 sel=tree3.selection()
 if not sel: messagebox.showwarning("Select","Click visitor to Check-Out"); return
 idx=int(sel[0]); data["visitors"][idx]["time_out"]=datetime.now().strftime("%Y-%m-%d %H:%M"); save_data(data); refresh_vis(); messagebox.showinfo("Checked Out","Visitor checked OUT ✅")
def delete_vis():
 sel=tree3.selection()
 if not sel: messagebox.showwarning("Select","Click visitor to Delete"); return
 idx=int(sel[0]); nm=data["visitors"][idx].get("name","")
 if messagebox.askyesno("DELETE?",f"DELETE {nm}?"):
  data["visitors"].pop(idx); save_data(data); clear_vis(); refresh_vis(); messagebox.showinfo("Deleted",f"{nm} deleted.")
tk.Button(left3,text="✅ LOG IN / SAVE",bg="#188038",fg="white",font=("Arial",11,"bold"),command=save_vis).pack(fill="x",pady=8)
tk.Button(left3,text="🚪 CHECK-OUT Selected",bg="#f9ab00",font=("Arial",11,"bold"),command=checkout_vis).pack(fill="x",pady=4)
tk.Button(left3,text="🗑️ DELETE",bg="#d93025",fg="white",font=("Arial",11,"bold"),command=delete_vis).pack(fill="x",pady=4)
tk.Button(left3,text="Clear Form",bg="#dadce0",command=clear_vis).pack(fill="x",pady=2)
bind_enter_chain([v_entries["name"],v_entries["phone"],v_entries["purpose"],v_entries["person"],v_entries["vehicle"]],save_vis)
right3=tk.Frame(tab3,bg="white"); right3.pack(side="right",fill="both",expand=True,padx=(0,10),pady=10)
tk.Button(right3,text="🚪 CHECK-OUT Selected",bg="#f9ab00",font=("Arial",10,"bold"),command=checkout_vis).pack(fill="x",padx=8,pady=(8,0))
tk.Label(right3,text="🔍 Search Visitor",bg="white",font=("Arial",9,"bold")).pack(anchor="w",padx=8,pady=(8,2))
vr=tk.Frame(right3,bg="white"); vr.pack(fill="x",padx=8); vis_search=tk.Entry(vr,font=("Arial",11)); vis_search.pack(side="left",fill="x",expand=True); tk.Button(vr,text="🔍 SEARCH",bg="#1a73e8",fg="white",font=("Arial",10,"bold"),command=refresh_vis).pack(side="left",padx=(5,0)); add_smart_search(vis_search,lambda: [v.get("name","") for v in data["visitors"]],refresh_vis)
vis_count=tk.Label(right3,text="",bg="white"); vis_count.pack(anchor="w",padx=8)
tree3=make_table(right3,("Name","Purpose","To See","Vehicle","In","Out")); bind_tree(tree3,on_sel_vis,delete_vis); add_right_click(tree3,on_sel_vis,delete_vis,checkout_vis,"Check-out")
# ===== TAB4 FINANCE =====
tab4=ttk.Frame(nb); nb.add(tab4,text="  💰 Finance  ")
_,left4,_=make_scroll_left(tab4,330)
tk.Label(left4,text="Add / Edit Income / Expense",font=("Arial",12,"bold"),bg="#f0f4f8").pack(anchor="w")
tk.Label(left4,text="Type",bg="#f0f4f8").pack(anchor="w"); type_var=tk.StringVar(value="Income"); type_cb=ttk.Combobox(left4,textvariable=type_var,values=["Income","Expense"],state="readonly"); type_cb.pack(fill="x",pady=(0,5))
tk.Label(left4,text="Description",bg="#f0f4f8").pack(anchor="w"); f_desc=tk.Entry(left4,width=28,validate="key",validatecommand=text_vcmd); f_desc.pack(fill="x",pady=(0,5))
tk.Label(left4,text="Amount (KSh)",bg="#f0f4f8").pack(anchor="w"); f_amt=money_row(left4)
sel_fin=[None]
def refresh_fin():
 for i in tree4.get_children(): tree4.delete(i)
 inc=sum(x.get("amount",0) for x in data["finance"] if x.get("type","").lower()=="income"); exp=sum(x.get("amount",0) for x in data["finance"] if x.get("type","").lower()=="expense"); fin_label.config(text=f"Income: KSh {inc:,.0f} | Expenses: KSh {exp:,.0f} | Balance: KSh {inc-exp:,.0f}")
 for idx,x in enumerate(data["finance"]): tree4.insert("", "end", iid=str(idx), values=(x.get("date",""),x.get("type",""),x.get("desc",""),f"KSh {x.get('amount',0):,.0f}"))
def clear_fin():
 f_desc.delete(0,tk.END); f_amt.delete(0,tk.END); type_var.set("Income"); sel_fin[0]=None
 try: f_desc.focus_set()
 except: pass
def save_fin():
 def _do():
  amt=validate_amount(f_amt.get(),"Finance Amount",1000000)
  if amt is None: return
  if sel_fin[0] is not None:
   x=data["finance"][sel_fin[0]]; x.update({"type":type_var.get(),"desc":f_desc.get(),"amount":amt}); save_data(data); refresh_fin(); clear_fin(); messagebox.showinfo("Updated","Finance updated!"); return
  data["finance"].append({"type":type_var.get(),"desc":f_desc.get(),"amount":amt,"date":datetime.now().strftime("%Y-%m-%d")}); save_data(data); refresh_fin(); clear_fin(); messagebox.showinfo("Saved","Finance saved!")
 run_prog("Saving finance",_do)
def on_sel_fin(e=None):
 sel=tree4.selection()
 if not sel: return
 idx=int(sel[0]); sel_fin[0]=idx; x=data["finance"][idx]; f_desc.delete(0,tk.END); f_desc.insert(0,x.get("desc","")); f_amt.delete(0,tk.END); f_amt.insert(0,str(int(float(x.get("amount",0))))); type_var.set(x.get("type","Income"))
def delete_fin():
 sel=tree4.selection()
 if not sel: messagebox.showwarning("Select","Click finance to Delete"); return
 idx=int(sel[0])
 if messagebox.askyesno("DELETE?",f"DELETE '{data['finance'][idx].get('desc','')}'?"):
  data["finance"].pop(idx); save_data(data); clear_fin(); refresh_fin(); messagebox.showinfo("Deleted","Deleted.")
tk.Button(left4,text="💾 SAVE",bg="#1a73e8",fg="white",font=("Arial",10,"bold"),command=save_fin).pack(fill="x",pady=8)
tk.Button(left4,text="🗑️ DELETE",bg="#d93025",fg="white",font=("Arial",10,"bold"),command=delete_fin).pack(fill="x",pady=4)
tk.Button(left4,text="Clear Form",bg="#dadce0",command=clear_fin).pack(fill="x",pady=2)
fin_label=tk.Label(left4,text="",font=("Arial",10,"bold"),bg="#f0f4f8"); fin_label.pack(pady=(8,0)); bind_enter_chain([type_cb,f_desc,f_amt],save_fin)
right4=tk.Frame(tab4,bg="white"); right4.pack(side="right",fill="both",expand=True,padx=(0,10),pady=10); tree4=make_table(right4,("Date","Type","Description","Amount")); bind_tree(tree4,on_sel_fin,delete_fin); add_right_click(tree4,on_sel_fin,delete_fin,None)
# ===== TAB5 PROMOTE =====
tab5=ttk.Frame(nb); nb.add(tab5,text="  ⬆️ Promote / Backup  ")
_,left5,_=make_scroll_left(tab5,330)
tk.Label(left5,text="Promote / Repeat",font=("Arial",12,"bold"),bg="#f0f4f8").pack(anchor="w")
tk.Label(left5,text="FROM Class",bg="#f0f4f8").pack(anchor="w"); from_e=tk.Entry(left5,width=28); from_e.pack(fill="x",pady=(0,5))
tk.Label(left5,text="TO Class",bg="#f0f4f8").pack(anchor="w"); to_e=tk.Entry(left5,width=28); to_e.pack(fill="x",pady=(0,5))
def do_promote():
 old=from_e.get().strip(); new=to_e.get().strip()
 if not old or not new: messagebox.showwarning("Missing","Enter FROM and TO"); return
 grp=[s for s in data["students"] if s.get("class","").lower()==old.lower()]
 if not grp: messagebox.showinfo("None",f"No students in {old}"); return
 for s in grp:
  if messagebox.askyesno("Promote?",f"Promote {s['name']} from {old} to {new}?\nYES=Promote, NO=Repeat"): s["class"]=new
  else: s["repeat_count"]=s.get("repeat_count",0)+1
 save_data(data); refresh_students(); refresh_arch(); messagebox.showinfo("Done","Promotion done!")
tk.Button(left5,text="⬆️ START PROMOTE",bg="#188038",fg="white",font=("Arial",11,"bold"),command=do_promote).pack(fill="x",pady=10)
def do_backup():
 save_data(data); nm=f"school_backup_{datetime.now().strftime('%Y-%m-%d_%H-%M')}.json"; p=os.path.join(BASE_DIR,nm)
 with open(p,"w") as f: json.dump(data,f,indent=2)
 messagebox.showinfo("Backup",f"Backup saved:\n{nm}")
tk.Button(left5,text="💾 BACKUP NOW",bg="#1a73e8",fg="white",font=("Arial",10,"bold"),command=do_backup).pack(fill="x")
right5=tk.Frame(tab5,bg="white"); right5.pack(side="right",fill="both",expand=True,padx=(0,10),pady=10); tk.Label(right5,text="Archived Learners",font=("Arial",11,"bold"),bg="white").pack(anchor="w",padx=8,pady=8); tree_arch=make_table(right5,("Name","Was Class","Reason","Date"))
def refresh_arch():
 for i in tree_arch.get_children(): tree_arch.delete(i)
 for s in data["archived_students"]: tree_arch.insert("", "end", values=(s.get("name",""),full_class(s),s.get("archive_reason",""),s.get("archived_date","")))
def del_arch():
 sel=tree_arch.selection()
 if not sel: return
 idx=int(sel[0])
 if messagebox.askyesno("DELETE?",f"DELETE archived {data['archived_students'][idx].get('name','')}?"): data["archived_students"].pop(idx); save_data(data); refresh_arch()
tree_arch.bind("<Delete>",lambda e: del_arch())
# ===== TAB6 CBE =====
tab6=ttk.Frame(nb); nb.add(tab6,text="  🖨️ CBE Report  ")
_,left6,_=make_scroll_left(tab6,330)
tk.Label(left6,text="CBE Report Form",font=("Arial",12,"bold"),bg="#f0f4f8").pack(anchor="w")
school_e=tk.Entry(left6,width=50,font=("Arial",11)) ; school_e.insert(0,lic_data.get('school_name') or '') ; school_e.pack(fill="x",padx=10,pady=2)
tk.Label(left6,text="Choose Learner",bg="#f0f4f8").pack(anchor="w"); rep_stu_var=tk.StringVar(); report_student_cb=ttk.Combobox(left6,textvariable=rep_stu_var,values=[f"{s.get('name','')} - {full_class(s)}" for s in data["students"]],state="readonly",width=28); report_student_cb.pack(fill="x",pady=(0,5))
tk.Label(left6,text="CBE Level",bg="#f0f4f8").pack(anchor="w"); level_var=tk.StringVar(value="Upper Primary (Grade 4-6)"); level_cb=ttk.Combobox(left6,textvariable=level_var,values=list(CBE_SUBJECTS.keys()),state="readonly"); level_cb.pack(fill="x",pady=(0,5))
tk.Label(left6,text="Term",bg="#f0f4f8").pack(anchor="w"); term_var=tk.StringVar(value="Term 2"); term_cb=ttk.Combobox(left6,textvariable=term_var,values=["Term 1","Term 2","Term 3"],state="readonly"); term_cb.pack(fill="x",pady=(0,5))
tk.Label(left6,text="Year - 2015 to 2030",bg="#f0f4f8").pack(anchor="w"); year_var=tk.StringVar(value="2026"); year_cb=ttk.Combobox(left6,textvariable=year_var,values=YEARS,state="readonly"); year_cb.pack(fill="x",pady=(0,5))
tk.Label(left6,text="Grading Scale",bg="#f0f4f8").pack(anchor="w"); scale_var=tk.StringVar(value="4-Level (PP - Grade 6) EE/ME/AE/BE"); scale_cb=ttk.Combobox(left6,textvariable=scale_var,values=["4-Level (PP - Grade 6) EE/ME/AE/BE","8-Level KJSEA (Grade 7-9) EE1-BE2"],state="readonly"); scale_cb.pack(fill="x",pady=(0,5))
marks_fr=tk.Frame(left6,bg="#f0f4f8"); marks_fr.pack(fill="x",pady=(8,0)); mark_entries={}; comment_entries={}; edit_key=[None]
def build_marks():
 for w in marks_fr.winfo_children(): w.destroy()
 mark_entries.clear(); comment_entries.clear(); tk.Label(marks_fr,text="Learning Areas - Marks 0-100",bg="#f0f4f8",font=("Arial",10,"bold")).pack(anchor="w"); ordered=[]
 for subj in CBE_SUBJECTS[level_var.get()]:
  r=tk.Frame(marks_fr,bg="#f0f4f8"); r.pack(fill="x",pady=(0,3)); tk.Label(r,text=subj,bg="#f0f4f8",width=20,anchor="w",font=("Arial",9)).pack(side="left"); e=tk.Entry(r,width=6,validate="key",validatecommand=digits_vcmd); e.pack(side="left"); mark_entries[subj]=e; ordered.append(e); tk.Label(r,text="/100",bg="#f0f4f8").pack(side="left",padx=3); c=tk.Entry(r,width=12,validate="key",validatecommand=text_vcmd); c.pack(side="left",padx=3); comment_entries[subj]=c; ordered.append(c)
 bind_enter_chain(ordered,lambda: generate_report())
level_cb.bind("<<ComboboxSelected>>",lambda e: build_marks()); build_marks()
tk.Label(left6,text="Attendance Present / Total",bg="#f0f4f8").pack(anchor="w",pady=(8,0)); af=tk.Frame(left6,bg="#f0f4f8"); af.pack(fill="x"); att_p=tk.Entry(af,width=8,validate="key",validatecommand=digits_vcmd); att_p.pack(side="left"); att_p.insert(0,"65"); tk.Label(af,text=" / ",bg="#f0f4f8").pack(side="left"); att_t=tk.Entry(af,width=8,validate="key",validatecommand=digits_vcmd); att_t.pack(side="left"); att_t.insert(0,"70")
tk.Label(left6,text="Conduct",bg="#f0f4f8").pack(anchor="w"); conduct_var=tk.StringVar(value="Good"); conduct_cb=ttk.Combobox(left6,textvariable=conduct_var,values=["Excellent","Very Good","Good","Satisfactory","Needs Improvement"],state="readonly"); conduct_cb.pack(fill="x",pady=(0,5))
tk.Label(left6,text="Co-Curricular",bg="#f0f4f8").pack(anchor="w"); cocurr_e=tk.Entry(left6,width=28,validate="key",validatecommand=text_vcmd); cocurr_e.insert(0,"Football, Music"); cocurr_e.pack(fill="x",pady=(0,5))
tk.Label(left6,text="Values",bg="#f0f4f8").pack(anchor="w"); values_e=tk.Entry(left6,width=28,validate="key",validatecommand=text_vcmd); values_e.insert(0,"Respectful, Responsible, Honest"); values_e.pack(fill="x",pady=(0,5))
tk.Label(left6,text="Teacher Remarks",bg="#f0f4f8").pack(anchor="w"); remarks_e=tk.Entry(left6,width=28,validate="key",validatecommand=text_vcmd); remarks_e.pack(fill="x",pady=(0,5))
tk.Label(left6,text="Headteacher Remarks",bg="#f0f4f8").pack(anchor="w"); ht_e=tk.Entry(left6,width=28,validate="key",validatecommand=text_vcmd); ht_e.insert(0,"Keep up the good work."); ht_e.pack(fill="x",pady=(0,5))
tk.Label(left6,text="Class Teacher Name",bg="#f0f4f8").pack(anchor="w"); teacher_e=tk.Entry(left6,width=28,validate="key",validatecommand=letters_vcmd); teacher_e.pack(fill="x",pady=(0,5))
tk.Label(left6,text="Next Term Opens - Click 📅 (1990-2036)",bg="#f0f4f8").pack(anchor="w"); next_e=date_row(left6); next_e.insert(0,"05/01/2027")
def open_html(html,fn):
 p=os.path.join(tempfile.gettempdir(),fn)
 with open(p,"w",encoding="utf-8") as f: f.write(html)
 webbrowser.open("file://"+p); messagebox.showinfo("Ready","Report opened in browser.\nPress Ctrl+P to Print / Save as PDF")
def load_rep(rep):
 edit_key[0]=rep.get("key"); rep_stu_var.set(f"{rep.get('learner','')} - {rep.get('full_class','')}"); level_var.set(rep.get("level","Upper Primary (Grade 4-6)")); term_var.set(rep.get("term","Term 2")); year_var.set(rep.get("year","2026")); scale_var.set(rep.get("scale","4-Level (PP - Grade 6) EE/ME/AE/BE")); build_marks()
 for k,v in rep.get("marks",{}).items():
  if k in mark_entries: mark_entries[k].delete(0,tk.END); mark_entries[k].insert(0,str(v))
 for k,v in rep.get("comments",{}).items():
  if k in comment_entries: comment_entries[k].delete(0,tk.END); comment_entries[k].insert(0,v)
 att_p.delete(0,tk.END); att_p.insert(0,str(rep.get("att_present","65"))); att_t.delete(0,tk.END); att_t.insert(0,str(rep.get("att_total","70"))); conduct_var.set(rep.get("conduct","Good")); cocurr_e.delete(0,tk.END); cocurr_e.insert(0,rep.get("cocurr","")); values_e.delete(0,tk.END); values_e.insert(0,rep.get("values","")); remarks_e.delete(0,tk.END); remarks_e.insert(0,rep.get("remarks","")); ht_e.delete(0,tk.END); ht_e.insert(0,rep.get("ht_remarks","")); teacher_e.delete(0,tk.END); teacher_e.insert(0,rep.get("teacher_name","")); next_e.delete(0,tk.END); next_e.insert(0,rep.get("next_term","")); nb.select(tab6); messagebox.showinfo("Editing",f"Editing report for {rep.get('learner','')}")
def build_html(stu,rep):
 rows=""; tot=0; cnt=0; is8="8-Level" in rep.get("scale","")
 for subj,m in rep.get("marks",{}).items():
  if is8: code,pts,rm=cbe_level_8(int(m)); lf=code
  else: code,pts,_,rm=cbe_level(int(m)); lf=f"{code} (Level {pts})"
  tot+=int(pts); cnt+=1; cmt=rep.get("comments",{}).get(subj,"") or rm; rows+=f"<tr><td>{subj}</td><td>{m}</td><td>{m}%</td><td><b>{lf}</b></td><td>{pts}</td><td>{cmt}</td></tr>"
 if cnt==0: return None
 avg=tot/cnt; overall="EE" if not is8 and avg>=3.5 else "ME" if not is8 and avg>=2.5 else "AE" if not is8 and avg>=1.5 else "BE" if not is8 else f"{avg:.1f} points"; school=school_e.get().strip() or "School"; fc=rep.get("full_class") or full_class(stu)
 return f"""<div style="font-family:Arial;padding:25px;max-width:900px;margin:auto"><div style="text-align:center;border-bottom:3px solid #1a73e8"><h1 style="color:#1a73e8">🏫 {school}</h1><p><b>CBE REPORT - {fc}</b><br>{rep.get('term','')} {rep.get('year','')} | {rep.get('level','')}</p></div><p><b>Name:</b> {stu.get('name','')} | <b>Class:</b> {fc} | <b>Boarding:</b> {stu.get('boarding','')} | <b>UPI:</b> {stu.get('upi','')} | <b>Joined:</b> {stu.get('date_joined','')}<br><b>Parent:</b> {stu.get('parent1_name','')} {stu.get('parent1_phone','')} | <b>Village:</b> {stu.get('parent1_village','')} | <b>Pickup:</b> {', '.join(stu.get('pickup',[]))}</p><table style="width:100%;border-collapse:collapse"><tr><th style="border:1px solid #333;padding:8px;background:#1a73e8;color:white">Area</th><th style="border:1px solid #333;padding:8px;background:#1a73e8;color:white">Marks</th><th style="border:1px solid #333;padding:8px;background:#1a73e8;color:white">%</th><th style="border:1px solid #333;padding:8px;background:#1a73e8;color:white">Level</th><th style="border:1px solid #333;padding:8px;background:#1a73e8;color:white">Points</th><th style="border:1px solid #333;padding:8px;background:#1a73e8;color:white">Comment</th></tr>{rows}</table><p><b>Summary:</b> {cnt} areas | Total {tot} | Avg {avg:.1f} | <b>Overall {overall}</b></p><p>Attendance: {rep.get('att_present','')} / {rep.get('att_total','')} | Conduct: {rep.get('conduct','')} | Values: {rep.get('values','')} | Co-Curricular: {rep.get('cocurr','')}</p><p>Teacher: {rep.get('remarks','')}<br>Headteacher: {rep.get('ht_remarks','')}</p><p>Teacher: {rep.get('teacher_name','')} Signature: __________ Date: {datetime.now().strftime('%d/%m/%Y')} | Headteacher Signature: __________ | Next Term: {rep.get('next_term','')}</p><p style="text-align:center;font-size:11px">Billy Savatia Mapesa | billysavatia@gmail.com | 0707312143, 0102012157 | CBE Report v3.0.3</p></div>"""
def generate_report():
 raw=rep_stu_var.get().strip()
 if not raw: messagebox.showwarning("Missing","Choose learner"); return
 name=raw.split(" - ")[0].strip(); stu=next((s for s in data["students"] if s.get("name")==name),None)
 if not stu: messagebox.showwarning("Not found","Learner not found"); return
 marks={}; comments={}
 for subj,e in mark_entries.items():
  r=e.get().strip()
  if not r: continue
  m=int(r)
  if m<0 or m>100: messagebox.showwarning("Invalid",f"{subj}: 0-100"); return
  marks[subj]=m; comments[subj]=comment_entries[subj].get().strip()
 if not marks: messagebox.showwarning("Missing","Enter at least 1 mark"); return
 key=edit_key[0] or f"{name}|{term_var.get()}|{year_var.get()}"
 rep={"key":key,"learner":name,"full_class":full_class(stu),"level":level_var.get(),"term":term_var.get(),"year":year_var.get(),"scale":scale_var.get(),"marks":marks,"comments":comments,"att_present":att_p.get(),"att_total":att_t.get(),"conduct":conduct_var.get(),"cocurr":cocurr_e.get(),"values":values_e.get(),"remarks":remarks_e.get(),"ht_remarks":ht_e.get(),"teacher_name":teacher_e.get(),"next_term":next_e.get(),"updated":datetime.now().strftime("%Y-%m-%d")}
 found=False
 for i,r in enumerate(data["reports"]):
  if r.get("key")==key: data["reports"][i]=rep; found=True; break
 if not found: data["reports"].append(rep)
 save_data(data); edit_key[0]=None; hb=build_html(stu,rep); open_html(f"<!DOCTYPE html><html><head><meta charset='utf-8'></head><body>{hb}</body></html>","cbe_report.html")
 try: refresh_bulk()
 except: pass
tk.Button(left6,text="📄 SAVE + GENERATE REPORT",bg="#1a73e8",fg="white",font=("Arial",11,"bold"),command=lambda: run_prog("Generating report",generate_report)).pack(fill="x",pady=8)
right6=tk.Frame(tab6,bg="white"); right6.pack(side="right",fill="both",expand=True,padx=(0,10),pady=10); tk.Label(right6,text="CBE Report v3.0.3:\n\n✅ EE / ME / AE / BE\n✅ Class + Stream: Grade 9 - Yellow\n✅ Joined Date\n✅ Year 2015-2030\n✅ Reports SAVED - EDIT later\n✅ Bulk - tick 95/100",bg="white",font=("Arial",11),justify="left").pack(anchor="w",padx=15,pady=15)
# ===== TAB7 BULK =====
tab7=ttk.Frame(nb); nb.add(tab7,text="  🖨️ Bulk Reports  ")
_,left7,_=make_scroll_left(tab7,330)
tk.Label(left7,text="Bulk Reports",font=("Arial",13,"bold"),bg="#f0f4f8").pack(anchor="w")
bulk_vars={}; bulk_search=tk.Entry(left7,width=28); tk.Label(left7,text="Search Bulk",bg="#f0f4f8").pack(anchor="w"); bulk_search.pack(fill="x",pady=(0,5)); bulk_search.bind("<KeyRelease>",lambda e: refresh_bulk())
tk.Label(left7,text="Filter Class",bg="#f0f4f8",font=("Arial",10,"bold")).pack(anchor="w"); bulk_class=tk.StringVar(value="All Classes"); bulk_class_cb=ttk.Combobox(left7,textvariable=bulk_class,values=["All Classes"]+CLASSES,state="readonly"); bulk_class_cb.pack(fill="x",pady=(0,5)); bulk_class_cb.bind("<<ComboboxSelected>>",lambda e: refresh_bulk())
tk.Label(left7,text="Filter Stream",bg="#f0f4f8",font=("Arial",10,"bold")).pack(anchor="w"); bulk_stream=tk.StringVar(value="All Streams"); bulk_stream_cb=ttk.Combobox(left7,textvariable=bulk_stream,values=["All Streams"]+STREAMS,state="readonly"); bulk_stream_cb.pack(fill="x",pady=(0,5)); bulk_stream_cb.bind("<<ComboboxSelected>>",lambda e: refresh_bulk())
tk.Label(left7,text="Filter Day / Boarder",bg="#f0f4f8",font=("Arial",10,"bold")).pack(anchor="w"); bulk_board=tk.StringVar(value="All - Day & Boarding"); bulk_board_cb=ttk.Combobox(left7,textvariable=bulk_board,values=["All - Day & Boarding","Day Scholar","Boarder"],state="readonly"); bulk_board_cb.pack(fill="x",pady=(0,5)); bulk_board_cb.bind("<<ComboboxSelected>>",lambda e: refresh_bulk())
tk.Label(left7,text="Term",bg="#f0f4f8").pack(anchor="w"); bulk_term=tk.StringVar(value="Term 2"); ttk.Combobox(left7,textvariable=bulk_term,values=["Term 1","Term 2","Term 3"],state="readonly").pack(fill="x",pady=(0,5))
tk.Label(left7,text="Year",bg="#f0f4f8").pack(anchor="w"); bulk_year=tk.StringVar(value="2026"); ttk.Combobox(left7,textvariable=bulk_year,values=YEARS,state="readonly").pack(fill="x",pady=(0,5))
def sel_all_bulk():
 for v in bulk_vars.values(): v.set(True)
 refresh_bulk()
def desel_all_bulk():
 for v in bulk_vars.values(): v.set(False)
 refresh_bulk()
tk.Button(left7,text="☑️ SELECT ALL",bg="#188038",fg="white",font=("Arial",11,"bold"),command=sel_all_bulk).pack(fill="x",pady=4)
tk.Button(left7,text="☐ DESELECT ALL",bg="#dadce0",font=("Arial",11,"bold"),command=desel_all_bulk).pack(fill="x",pady=4)
def edit_bulk():
 for nm,v in bulk_vars.items():
  if v.get():
   rep=next((r for r in data["reports"] if r.get("learner")==nm and r.get("term")==bulk_term.get() and r.get("year")==bulk_year.get()),None)
   if rep: load_rep(rep); return
   else: rep_stu_var.set(nm); term_var.set(bulk_term.get()); year_var.set(bulk_year.get()); nb.select(tab6); messagebox.showinfo("New",f"No saved report for {nm}."); return
 messagebox.showwarning("Tick One","Tick at least one learner to Edit.")
tk.Button(left7,text="✏️ EDIT TICKED",bg="#f9ab00",font=("Arial",11,"bold"),command=edit_bulk).pack(fill="x",pady=4)
def print_bulk():
 ticked=[n for n,v in bulk_vars.items() if v.get()]
 if not ticked: messagebox.showwarning("Tick Some","Tick at least one learner."); return
 parts=[]; missing=[]
 for nm in ticked:
  stu=next((s for s in data["students"] if s.get("name")==nm),None)
  if not stu: continue
  rep=next((r for r in data["reports"] if r.get("learner")==nm and r.get("term")==bulk_term.get() and r.get("year")==bulk_year.get()),None)
  if not rep: missing.append(nm); continue
  h=build_html(stu,rep)
  if h: parts.append(h)
 if missing: messagebox.showwarning("No Report",f"{len(missing)} have NO report for {bulk_term.get()} {bulk_year.get()}")
 if not parts: return
 open_html(f"<!DOCTYPE html><html><head><meta charset='utf-8'></head><body>{''.join(parts)}</body></html>","bulk_reports.html"); messagebox.showinfo("Bulk Ready",f"Printing {len(parts)} reports.")
tk.Button(left7,text="🖨️ PRINT TICKED",bg="#1a73e8",fg="white",font=("Arial",12,"bold"),command=print_bulk).pack(fill="x",pady=8)
bulk_count=tk.Label(left7,text="",font=("Arial",10,"bold"),bg="#f0f4f8"); bulk_count.pack(pady=5)
right7=tk.Frame(tab7,bg="white"); right7.pack(side="right",fill="both",expand=True,padx=(0,10),pady=10); tk.Label(right7,text="Tick learners to print - Untick to skip",bg="white",font=("Arial",11,"bold")).pack(anchor="w",padx=8,pady=8)
bf=tk.Frame(right7,bg="white"); bf.pack(fill="both",expand=True,padx=8); bc=tk.Canvas(bf,bg="white",highlightthickness=0); bs=ttk.Scrollbar(bf,orient="vertical",command=bc.yview); bi=tk.Frame(bc,bg="white"); bi.bind("<Configure>",lambda e: bc.configure(scrollregion=bc.bbox("all"))); bc.create_window((0,0),window=bi,anchor="nw"); bc.configure(yscrollcommand=bs.set); bc.pack(side="left",fill="both",expand=True); bs.pack(side="right",fill="y")
def refresh_bulk():
 for w in bi.winfo_children(): w.destroy()
 q=bulk_search.get().lower().strip(); shown=0
 for s in data["students"]:
  nm=s.get("name","")
  if q and q not in nm.lower() and q not in s.get("class","").lower(): continue
  if bulk_class.get()!="All Classes" and s.get("class")!=bulk_class.get(): continue
  if bulk_stream.get()!="All Streams" and s.get("stream","No Stream")!=bulk_stream.get(): continue
  if bulk_board.get()!="All - Day & Boarding" and s.get("boarding","Day Scholar")!=bulk_board.get(): continue
  if nm not in bulk_vars: bulk_vars[nm]=tk.BooleanVar(value=True)
  row=tk.Frame(bi,bg="white"); row.pack(fill="x",pady=2); tk.Checkbutton(row,variable=bulk_vars[nm],bg="white").pack(side="left"); has=any(r.get("learner")==nm and r.get("term")==bulk_term.get() and r.get("year")==bulk_year.get() for r in data["reports"]); tk.Label(row,text=f"{nm} - {full_class(s)} - {s.get('boarding','')} {'✅ Saved' if has else '⚠️ No Report'}",bg="white",font=("Arial",11),anchor="w").pack(side="left",fill="x",expand=True); shown+=1
 bulk_count.config(text=f"Ticked: {sum(1 for v in bulk_vars.values() if v.get())} | Showing: {shown} | Total: {len(data['students'])}")
# ===== TAB8 DOWNLOAD - DYNAMIC v3.0.3 =====
tab8=ttk.Frame(nb); nb.add(tab8,text="  ⬇️ Download  ")
_,left8,_=make_scroll_left(tab8,330)
tk.Label(left8,text="Download / Export",font=("Arial",13,"bold"),bg="#f0f4f8").pack(anchor="w",pady=(0,5))
tk.Label(left8,text="Category - Pick one, options below change!",bg="#f0f4f8",font=("Arial",10,"bold"),fg="#d93025").pack(anchor="w"); dl_cat=tk.StringVar(value="Learners"); dl_cat_cb=ttk.Combobox(left8,textvariable=dl_cat,values=["Learners","Staff & Payroll","Visitors","Finance","SMS Log","All"],state="readonly"); dl_cat_cb.pack(fill="x",pady=(0,5))
# Learner options frame - shown only for Learners / All
dl_learner_frame=tk.Frame(left8,bg="#f0f4f8"); dl_learner_frame.pack(fill="x")
tk.Label(dl_learner_frame,text="Class / Grade (Learners only)",bg="#f0f4f8",font=("Arial",10,"bold"),fg="#1a73e8").pack(anchor="w"); dl_class=tk.StringVar(value="All Classes"); ttk.Combobox(dl_learner_frame,textvariable=dl_class,values=["All Classes"]+CLASSES,state="readonly").pack(fill="x",pady=(0,5))
tk.Label(dl_learner_frame,text="Stream (Learners only)",bg="#f0f4f8",font=("Arial",10,"bold"),fg="#1a73e8").pack(anchor="w"); dl_stream=tk.StringVar(value="All Streams"); ttk.Combobox(dl_learner_frame,textvariable=dl_stream,values=["All Streams"]+STREAMS,state="readonly").pack(fill="x",pady=(0,5))
tk.Label(dl_learner_frame,text="Day / Boarder (Learners only)",bg="#f0f4f8",font=("Arial",10,"bold"),fg="#188038").pack(anchor="w"); dl_board=tk.StringVar(value="All - Day & Boarding"); ttk.Combobox(dl_learner_frame,textvariable=dl_board,values=["All - Day & Boarding","Day Scholar","Boarder"],state="readonly").pack(fill="x",pady=(0,5))
# Staff options frame - shown only for Staff
dl_staff_frame=tk.Frame(left8,bg="#e8f0fe")
tk.Label(dl_staff_frame,text="Staff Type (Staff only)",bg="#e8f0fe",font=("Arial",10,"bold"),fg="#1a73e8").pack(anchor="w"); dl_staff_type=tk.StringVar(value="All Staff"); ttk.Combobox(dl_staff_frame,textvariable=dl_staff_type,values=["All Staff","Teaching","Non-Teaching"],state="readonly").pack(fill="x",pady=(0,5))
tk.Label(dl_staff_frame,text="Role contains (Staff only) - leave blank for All",bg="#e8f0fe",font=("Arial",9)).pack(anchor="w"); dl_staff_role=tk.Entry(dl_staff_frame,width=28); dl_staff_role.pack(fill="x",pady=(0,5))
# Finance options
dl_finance_frame=tk.Frame(left8,bg="#f0f4f8")
tk.Label(dl_finance_frame,text="Finance Type (Finance only)",bg="#f0f4f8",font=("Arial",10,"bold")).pack(anchor="w"); dl_fin_type=tk.StringVar(value="All - Income & Expense"); ttk.Combobox(dl_finance_frame,textvariable=dl_fin_type,values=["All - Income & Expense","Income","Expense"],state="readonly").pack(fill="x",pady=(0,5))
# SMS options
dl_sms_frame=tk.Frame(left8,bg="#f0f4f8")
tk.Label(dl_sms_frame,text="SMS Kind (SMS Log only)",bg="#f0f4f8",font=("Arial",10,"bold")).pack(anchor="w"); dl_sms_kind=tk.StringVar(value="All SMS"); ttk.Combobox(dl_sms_frame,textvariable=dl_sms_kind,values=["All SMS","Check-In","Check-Out","Not Picked","Staff Late","Test"],state="readonly").pack(fill="x",pady=(0,5))
# Common - Period + Format always shown
tk.Label(left8,text="Period (All Categories)",bg="#f0f4f8",font=("Arial",10,"bold")).pack(anchor="w"); dl_per=tk.StringVar(value="All Time"); ttk.Combobox(left8,textvariable=dl_per,values=["All Time","Today","This Week","This Month"]+[f"Year {y}" for y in YEARS],state="readonly").pack(fill="x",pady=(0,5))
tk.Label(left8,text="Format",bg="#f0f4f8",font=("Arial",10,"bold")).pack(anchor="w"); dl_fmt=tk.StringVar(value="Excel (CSV) - Opens in Excel"); ttk.Combobox(left8,textvariable=dl_fmt,values=["Excel (CSV) - Opens in Excel","PDF - For Printing"],state="readonly").pack(fill="x",pady=(0,5))
def update_dl_options(*a):
 cat=dl_cat.get()
 for fr in [dl_learner_frame,dl_staff_frame,dl_finance_frame,dl_sms_frame]: fr.pack_forget()
 if cat in ("Learners","All"): dl_learner_frame.pack(fill="x",before=dl_per.master.winfo_children()[0] if False else None) if False else dl_learner_frame.pack(fill="x")
 # Re-order: simpler - pack in order: learner, staff, finance, sms, then period already below - we use pack_forget + pack, order will be after category, before period is not guaranteed but visible is what matters
 if cat=="Staff & Payroll": dl_staff_frame.pack(fill="x")
 if cat=="Finance": dl_finance_frame.pack(fill="x")
 if cat=="SMS Log": dl_sms_frame.pack(fill="x")
dl_cat.trace_add("write",update_dl_options); update_dl_options()
def do_dl():
 cat=dl_cat.get(); per=dl_per.get(); fmt=dl_fmt.get(); cf=dl_class.get(); sf=dl_stream.get(); bf2=dl_board.get()
 learners=[s for s in data["students"] if in_period(s.get("date_joined",s.get("created","")),per) and (cf=="All Classes" or s.get("class")==cf) and (sf=="All Streams" or s.get("stream","No Stream")==sf) and (bf2=="All - Day & Boarding" or s.get("boarding","Day Scholar")==bf2)]
 for s in learners: s["full_class"]=full_class(s)
 staff=[t for t in data["teachers"] if in_period(t.get("created",""),per) and (dl_staff_type.get()=="All Staff" or t.get("staff_type","Teaching")==dl_staff_type.get()) and (not dl_staff_role.get().strip() or dl_staff_role.get().strip().lower() in t.get("role","").lower())]
 for t in staff: t["staff_type"]=t.get("staff_type","Teaching"); t["category"]=staff_category_str(t)
 visitors=[v for v in data["visitors"] if in_period(v.get("time_in","")[:10],per)]
 finance=[f for f in data["finance"] if in_period(f.get("date",""),per) and (dl_fin_type.get()=="All - Income & Expense" or f.get("type","")==dl_fin_type.get())]
 smslog=[x for x in data.get("sms_log",[]) if in_period(x.get("time","")[:10],per) and (dl_sms_kind.get()=="All SMS" or x.get("kind","")==dl_sms_kind.get())]
 if cat=="Learners": ds=[("Learners",learners,["name","full_class","class","stream","boarding","date_joined","upi","parent1_name","parent1_phone","parent1_village","attendance","check_in","check_out"])]
 elif cat=="Staff & Payroll": ds=[("Staff",staff,["staff_id","name","staff_type","category","role","id_type","id_number","kra_pin","bio_id","phone","gross","net","attendance","check_in","check_out","late_msg","date_joined"])]
 elif cat=="Visitors": ds=[("Visitors",visitors,["name","phone","purpose","person","vehicle","time_in","time_out"])]
 elif cat=="Finance": ds=[("Finance",finance,["date","type","desc","amount"])]
 elif cat=="SMS Log": ds=[("SMS Log",smslog,["time","to","kind","message","status"])]
 else: ds=[("Learners",learners,["name","full_class","class","stream","boarding","parent1_name","parent1_phone","attendance","check_in","check_out"]),("Staff",staff,["staff_id","name","staff_type","category","role","gross","net","attendance","check_in","check_out","late_msg"]),("Visitors",visitors,["name","phone","purpose","time_in"]),("Finance",finance,["date","type","desc","amount"]),("SMS Log",smslog,["time","to","kind","message","status"])]
 ts=datetime.now().strftime("%Y-%m-%d_%H-%M"); safe=cat.replace(" & ","_").replace(" ","_")
 if "Excel" in fmt:
  fn=f"{safe}_{cf.replace(' ','_')}_{sf}_{bf2.replace(' ','_')}_{per.replace(' ','_')}_{ts}.csv"; path=os.path.join(BASE_DIR,fn)
  with open(path,"w",newline="",encoding="utf-8") as f:
   w=csv.writer(f)
   for title,rows,cols in ds:
    w.writerow([f"{title} - {per} - Class {cf} Stream {sf} {bf2} - {ts}"]); w.writerow(cols)
    for r in rows: w.writerow([r.get(c,"") for c in cols])
    w.writerow([])
  messagebox.showinfo("Downloaded",f"Excel saved:\n{fn}\nLearners: {len(learners)} | Staff: {len(staff)} | SMS: {len(smslog)}")
 else:
  rh=""
  for title,rows,cols in ds:
   rh+=f"<h2>{title} - {per} - {cf} {sf} {bf2}</h2><table style='width:100%;border-collapse:collapse'><tr>"+"".join([f"<th style='border:1px solid #333;padding:6px;background:#1a73e8;color:white'>{c}</th>" for c in cols])+"</tr>"
   for r in rows: rh+="<tr>"+"".join([f"<td style='border:1px solid #333;padding:6px'>{r.get(c,'')}</td>" for c in cols])+"</tr>"
   rh+="</table>"
  open_html(f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>body{{font-family:Arial;padding:25px}}</style></head><body><h1>Download - {cat} - {per}</h1><p>{ts}</p>{rh}</body></html>","download.html")
tk.Button(left8,text="⬇️ DOWNLOAD NOW",bg="#188038",fg="white",font=("Arial",12,"bold"),command=do_dl).pack(fill="x",pady=10)
tk.Label(left8,text="v3.0.3 Download:\nLearners: Grade 9 - Yellow\nStaff: Teaching - Teacher\nNon-Teaching - Cook",bg="#f0f4f8",font=("Arial",10,"bold"),fg="#1a73e8").pack(anchor="w",pady=8)
right8=tk.Frame(tab8,bg="white"); right8.pack(side="right",fill="both",expand=True,padx=(0,10),pady=10); tk.Label(right8,text="How Download Works - DYNAMIC:\n\n1. Pick Category FIRST\n2. Options below CHANGE:\n   Learners -> Class + Stream + Day/Board\n   Staff -> Staff Type + Role\n   Finance -> Income / Expense\n   SMS Log -> Kind\n   Visitors / All -> Only Period\n3. Pick Period + Format\n4. DOWNLOAD NOW",bg="white",font=("Arial",12),justify="left").pack(anchor="w",padx=15,pady=15)
# ===== TAB9 SMS =====
tab9=ttk.Frame(nb); nb.add(tab9,text="  📱 SMS  ")

# --- ADDED: IMPORTS + SETTINGS TABS ---
try:
    tab_imp = tk.Frame(nb); nb.add(tab_imp, text="Imports")
    tk.Label(tab_imp, text="IMPORTS - Learners / Staff from CSV", font=("Arial",14,"bold"), bg="#0F4C81", fg="white").pack(fill="x", pady=5)
    tk.Label(tab_imp, text="CSV columns for Learners: name, full_class, gender, parent_phone  |  For Staff: name, role, phone", font=("Arial",10)).pack(pady=5)
    imp_log = tk.Text(tab_imp, height=12); imp_log.pack(fill="both", expand=True, padx=10, pady=5)
    def do_import():
        from tkinter import filedialog
        import csv
        f = filedialog.askopenfilename(filetypes=[("CSV","*.csv")])
        if not f: return
        try:
            rows = list(csv.DictReader(open(f, encoding="utf-8-sig")))
            added=0
            for r in rows:
                nm = (r.get("name") or r.get("Name") or "").strip()
                if not nm: continue
                if "full_class" in r or "class" in r:
                    data.setdefault("students", []).append({"name": nm, "full_class": r.get("full_class") or r.get("class") or "", "gender": r.get("gender") or "", "parent_phone": r.get("parent_phone") or ""})
                else:
                    data.setdefault("staff", []).append({"name": nm, "role": r.get("role") or "", "phone": r.get("phone") or ""})
                added+=1
            try: save_data()
            except Exception: pass
            try: refresh_students()
            except Exception: pass
            imp_log.insert("end", f"Imported {added} rows from {f}\n")
        except Exception as e:
            imp_log.insert("end", f"Import failed: {e}\n")
    tk.Button(tab_imp, text="CHOOSE CSV FILE & IMPORT", bg="#1A7A3A", fg="white", font=("Arial",11,"bold"), command=do_import).pack(pady=8)
    tk.Button(tab_imp, text="DOWNLOAD SAMPLE CSV FORMAT", bg="#0F4C81", fg="white", command=lambda: imp_log.insert("end","Sample: name,full_class,gender,parent_phone\nExample: John Doe,Grade 5,Male,0712345678\n")).pack(pady=3)

    tab_set = tk.Frame(nb); nb.add(tab_set, text="Settings")
    tk.Label(tab_set, text="SETTINGS", font=("Arial",16,"bold"), bg="#0F4C81", fg="white").pack(fill="x", pady=5)
    set_nb = ttk.Notebook(tab_set); set_nb.pack(fill="both", expand=True, padx=10, pady=10)
    f_about = tk.Frame(set_nb); f_sup = tk.Frame(set_nb); f_lic = tk.Frame(set_nb)
    set_nb.add(f_about, text="About"); set_nb.add(f_sup, text="Support"); set_nb.add(f_lic, text="Licence / Agreement")
    tk.Label(f_about, text="SCHOOL MANAGER SYSTEM", font=("Arial",16,"bold")).pack(pady=10)
    tk.Label(f_about, text="Version 3.0.3  |  CBE / CBC Ready  |  For Schools in Kenya", font=("Arial",11)).pack()
    tk.Label(f_about, text="A complete school management system:\nLearners, Staff, Visitors, Finance, CBE Reports,\nPromotion, Backup, Bulk Reports, Downloads, SMS, Imports.", font=("Arial",11), justify="left").pack(pady=10)
    try: tk.Label(f_about, text="School: " + str(data.get("school_name","")), font=("Arial",11,"bold")).pack()
    except Exception: pass
    tk.Label(f_about, text="Built for daily school use - fast, offline, secure.\n(c) School Manager System. All rights reserved.", font=("Arial",10)).pack(pady=10)
    tk.Label(f_sup, text="SUPPORT", font=("Arial",16,"bold")).pack(pady=10)
    tk.Label(f_sup, text="Need help? Contact support:\n\n1. Check Backup first - always backup before updates\n2. Note the exact error message / screenshot\n3. Tell support your school name + version 3.0.3\n\nSupport channels (update with your real contacts):\nWhatsApp: [Add your number]\nEmail: [Add your email]\nPhone: [Add your phone]\nWorking hours: Mon-Fri, 8am-5pm\n\nFAQ:\n- Forgot data? Restore from Backup file.\n- SMS not sending? Check SMS Settings + API key + credit.\n- Report wrong? Verify marks entered, then regenerate.", font=("Arial",11), justify="left").pack(padx=10)
    tx_lic = tk.Text(f_lic); tx_lic.pack(fill="both", expand=True, padx=10, pady=10)
    try: tx_lic.insert("1.0", LICENCE_TEXT)
    except Exception: tx_lic.insert("1.0", "Licence Agreement - see startup screen.")
    tx_lic.config(state="disabled")
except Exception as e:
    print("extras error:", e)
_,left9,_=make_scroll_left(tab9,330)
tk.Label(left9,text="📱 SMS Settings - Africa's Talking",font=("Arial",13,"bold"),bg="#f0f4f8").pack(anchor="w")
tk.Label(left9,text="Status: TRIAL MODE - Waiting for Africa's Talking Sign Up",bg="#fff3cd",font=("Arial",10,"bold"),fg="#856404").pack(fill="x",pady=5)
tk.Label(left9,text="When you sign up, paste here:\n1. Username\n2. API Key\n3. Sender ID (e.g. KAKAMEGA)\nThen SAVE. Same code sends REAL SMS.",bg="#f0f4f8",font=("Arial",9)).pack(anchor="w",pady=5)
tk.Label(left9,text="Africa's Talking Username",bg="#f0f4f8",font=("Arial",10,"bold")).pack(anchor="w"); sms_user_e=tk.Entry(left9,width=28); sms_user_e.insert(0,data.get("sms_settings",{}).get("username","")); sms_user_e.pack(fill="x",pady=(0,5))
tk.Label(left9,text="Africa's Talking API Key (leave blank = TRIAL)",bg="#f0f4f8",font=("Arial",10,"bold")).pack(anchor="w"); sms_key_e=tk.Entry(left9,width=28); sms_key_e.insert(0,data.get("sms_settings",{}).get("api_key","")); sms_key_e.pack(fill="x",pady=(0,5))
tk.Label(left9,text="Sender ID (e.g. KAKAMEGA)",bg="#f0f4f8",font=("Arial",10,"bold")).pack(anchor="w"); sms_sender_e=tk.Entry(left9,width=28); sms_sender_e.insert(0,data.get("sms_settings",{}).get("sender_id","KAKAMEGA")); sms_sender_e.pack(fill="x",pady=(0,5))
tk.Label(left9,text="Test Phone (+254...)",bg="#f0f4f8",font=("Arial",10,"bold")).pack(anchor="w"); sms_test_phone=tk.Entry(left9,width=28,validate="key",validatecommand=digits_vcmd); sms_test_phone.pack(fill="x",pady=(0,5))
tk.Label(left9,text="Test Message",bg="#f0f4f8",font=("Arial",10,"bold")).pack(anchor="w"); sms_test_msg=tk.Entry(left9,width=28); sms_test_msg.insert(0,"Hello, this is a test SMS from Kakamega School."); sms_test_msg.pack(fill="x",pady=(0,5))
def save_sms_settings():
 data["sms_settings"]["username"]=sms_user_e.get().strip(); data["sms_settings"]["api_key"]=sms_key_e.get().strip(); data["sms_settings"]["sender_id"]=sms_sender_e.get().strip() or "KAKAMEGA"; data["sms_settings"]["enabled"]=sms_var.get(); save_data(data)
 if data["sms_settings"]["api_key"]: messagebox.showinfo("Saved - REAL MODE","SMS Settings saved.\nAPI Key present → Next SMS will send for REAL.")
 else: messagebox.showinfo("Saved", "SMS Settings saved.")
 refresh_sms_log()
tk.Button(left9,text="💾 SAVE SMS SETTINGS",bg="#1a73e8",fg="white",font=("Arial",11,"bold"),command=save_sms_settings).pack(fill="x",pady=8)
def send_test_sms():
 ph=sms_test_phone.get().strip()
 if not ph: messagebox.showwarning("Missing","Enter Test Phone"); return
 if not ph.startswith("+"): ph="+"+ph
 send_sms(ph,sms_test_msg.get(),"Test",show_popup=True)
tk.Button(left9,text="📱 SEND TEST SMS (Trial)",bg="#188038",fg="white",font=("Arial",11,"bold"),command=send_test_sms).pack(fill="x",pady=4)
def clear_sms_log():
 if messagebox.askyesno("Clear?","Clear ALL SMS Log?"):
  data["sms_log"]=[]; save_data(data); refresh_sms_log(); messagebox.showinfo("Cleared","SMS Log cleared.")
tk.Button(left9,text="🗑️ CLEAR SMS LOG",bg="#d93025",fg="white",font=("Arial",10,"bold"),command=clear_sms_log).pack(fill="x",pady=4)
sms_count_label=tk.Label(left9,text="",font=("Arial",10,"bold"),bg="#f0f4f8"); sms_count_label.pack(pady=8)
tk.Label(left9,text="Developer / Licence Support:",font=("Arial",10,"bold"),bg="#f0f4f8",fg="#1a73e8").pack(anchor="w",pady=(10,0))
tk.Label(left9,text="Billy Savatia Mapesa\nbillysavatia@gmail.com\n0707312143, 0102012157",font=("Arial",10),bg="#f0f4f8",justify="left").pack(anchor="w")
right9=tk.Frame(tab9,bg="white"); right9.pack(side="right",fill="both",expand=True,padx=(0,10),pady=10)
tk.Label(right9,text="📱 SMS Log - Every Check-In / Check-Out / Not Picked / Late is logged here",bg="white",font=("Arial",11,"bold")).pack(anchor="w",padx=8,pady=8)
tree_sms=make_table(right9,("Time","To","Kind","Message","Status"))
def refresh_sms_log():
 try:
  for i in tree_sms.get_children(): tree_sms.delete(i)
  for idx,x in enumerate(data.get("sms_log",[])):
   tree_sms.insert("", "end", iid=str(idx), values=(x.get("time",""),x.get("to",""),x.get("kind",""),x.get("message","")[:80],x.get("status","")))
  sms_count_label.config(text=f"Total SMS Logged: {len(data.get('sms_log',[]))} | Trial: {sum(1 for x in data.get('sms_log',[]) if 'TRIAL' in x.get('status',''))} | Real: {sum(1 for x in data.get('sms_log',[]) if 'SENT' in x.get('status',''))}")
 except: pass
def on_close():
 root.destroy()
root.protocol("WM_DELETE_WINDOW",on_close)
refresh_students(); refresh_teachers(); refresh_vis(); refresh_fin(); refresh_arch()
try: refresh_bulk()
except: pass
try: refresh_sms_log()
except: pass
# ===== v3.1.0 ROLE CONTROL + USERS TAB =====
try:
  role=CURRENT_USER.get("role","Admin")
  if role=="Teacher":
    for _t in [tab4,tab9]:
      try: nb.hide(_t)
      except: pass
  elif role=="Bursar":
    for _t in [tab2,tab6,tab7]:
      try: nb.hide(_t)
      except: pass
  if role=="Admin":
    tabU=ttk.Frame(nb); nb.add(tabU,text="  Users / Login  ")
    _l,_leftU,_=make_scroll_left(tabU,340)
    tk.Label(_leftU,text="Add New User",font=("Arial",12,"bold"),bg="#f0f4f8").pack(anchor="w")
    tk.Label(_leftU,text="Full Name",bg="#f0f4f8").pack(anchor="w"); nu_name=tk.Entry(_leftU,width=28); nu_name.pack(fill="x",pady=2)
    tk.Label(_leftU,text="Username",bg="#f0f4f8").pack(anchor="w"); nu_user=tk.Entry(_leftU,width=28); nu_user.pack(fill="x",pady=2)
    tk.Label(_leftU,text="Password",bg="#f0f4f8").pack(anchor="w"); nu_pass=tk.Entry(_leftU,width=28,show="*"); nu_pass.pack(fill="x",pady=2)
    tk.Label(_leftU,text="Role",bg="#f0f4f8").pack(anchor="w"); nu_role=tk.StringVar(value="Teacher"); ttk.Combobox(_leftU,textvariable=nu_role,values=["Admin","Teacher","Bursar"],state="readonly").pack(fill="x",pady=2)
    def _refresh_users():
      for _i in treeU.get_children(): treeU.delete(_i)
      for _x in load_users(): treeU.insert("","end",values=(_x.get("fullname",""),_x.get("username",""),_x.get("role","")))
    def _add_user():
      n=nu_name.get().strip(); u=nu_user.get().strip(); p=nu_pass.get().strip(); r=nu_role.get()
      if not n or not u or not p: messagebox.showwarning("Missing","Fill Full Name, Username and Password."); return
      us=load_users()
      if any(x.get("username","").lower()==u.lower() for x in us): messagebox.showwarning("Exists","That username already exists."); return
      us.append({"username":u,"password":hash_pw(p),"fullname":n,"role":r}); save_users(us); _refresh_users(); messagebox.showinfo("Added","User "+u+" ("+r+") added."); nu_name.delete(0,tk.END); nu_user.delete(0,tk.END); nu_pass.delete(0,tk.END)
    def _del_user():
      sel=treeU.selection()
      if not sel: messagebox.showwarning("Select","Select a user to delete."); return
      vals=treeU.item(sel[0],"values"); uname=vals[1]
      if uname.lower()=="admin": messagebox.showwarning("No","Cannot delete main admin."); return
      if not messagebox.askyesno("Delete?","Delete user "+uname+"?"): return
      us=[x for x in load_users() if x.get("username")!=uname]; save_users(us); _refresh_users()
    def _change_my_pw():
      w=tk.Toplevel(root); w.title("Change My Password"); w.geometry("380x220")
      tk.Label(w,text="New Password for "+CURRENT_USER.get("username")).pack(pady=10)
      e1=tk.Entry(w,show="*"); e1.pack(pady=3)
      tk.Label(w,text="Confirm Password").pack()
      e2=tk.Entry(w,show="*"); e2.pack(pady=3)
      def _save_pw():
        if e1.get()!=e2.get() or not e1.get(): messagebox.showwarning("Error","Passwords do not match."); return
        us=load_users()
        for x in us:
          if x.get("username")==CURRENT_USER.get("username"): x["password"]=hash_pw(e1.get())
        save_users(us); messagebox.showinfo("Done","Password changed. Use new password next login."); w.destroy()
      tk.Button(w,text="SAVE NEW PASSWORD",bg="#188038",fg="white",command=_save_pw).pack(pady=10)
    tk.Button(_leftU,text="ADD USER",bg="#188038",fg="white",font=("Arial",11,"bold"),command=_add_user).pack(fill="x",pady=6)
    tk.Button(_leftU,text="DELETE SELECTED USER",bg="#d93025",fg="white",font=("Arial",10,"bold"),command=_del_user).pack(fill="x",pady=3)
    tk.Button(_leftU,text="CHANGE MY PASSWORD",bg="#1a73e8",fg="white",font=("Arial",10,"bold"),command=_change_my_pw).pack(fill="x",pady=3)
    tk.Label(_leftU,text="Logged in as: "+str(CURRENT_USER.get("fullname"))+" ("+str(CURRENT_USER.get("role"))+")",bg="#e8f0fe",font=("Arial",9,"bold"),justify="left").pack(fill="x",pady=10)
    _rU=tk.Frame(tabU,bg="white"); _rU.pack(side="right",fill="both",expand=True,padx=(0,10),pady=10)
    tk.Label(_rU,text="All Users - Who can login",bg="white",font=("Arial",11,"bold")).pack(anchor="w",padx=8,pady=8)
    treeU=make_table(_rU,("Full Name","Username","Role")); _refresh_users()
except Exception as _e:
  print("Users tab error:",_e)
# ===== v3.1.0 MY ACCOUNT - FOR ALL ROLES =====
try:
  tabM=ttk.Frame(nb); nb.add(tabM,text="  My Account  ")
  _l,_leftM,_=make_scroll_left(tabM,400)
  tk.Label(_leftM,text="My Account",font=("Arial",14,"bold"),bg="#f0f4f8").pack(anchor="w",pady=5)
  tk.Label(_leftM,text="Logged in as: "+str(CURRENT_USER.get("fullname"))+" ("+str(CURRENT_USER.get("username"))+")\nRole: "+str(CURRENT_USER.get("role")),bg="#e8f0fe",font=("Arial",11,"bold"),justify="left").pack(fill="x",pady=8)
  tk.Label(_leftM,text="New Password",bg="#f0f4f8",font=("Arial",11,"bold")).pack(anchor="w",pady=(10,0))
  mp1=tk.Entry(_leftM,width=28,show="*"); mp1.pack(fill="x",pady=3)
  tk.Label(_leftM,text="Confirm New Password",bg="#f0f4f8",font=("Arial",11,"bold")).pack(anchor="w")
  mp2=tk.Entry(_leftM,width=28,show="*"); mp2.pack(fill="x",pady=3)
  def _save_my_pw2():
    if not mp1.get() or mp1.get()!=mp2.get(): messagebox.showwarning("Error","Passwords do not match or are empty."); return
    us=load_users()
    for x in us:
      if x.get("username")==CURRENT_USER.get("username"): x["password"]=hash_pw(mp1.get())
    save_users(us); messagebox.showinfo("Done","Password changed! Use new password next time you login."); mp1.delete(0,tk.END); mp2.delete(0,tk.END)
  tk.Button(_leftM,text="SAVE NEW PASSWORD",bg="#188038",fg="white",font=("Arial",11,"bold"),command=_save_my_pw2).pack(fill="x",pady=10)
  tk.Label(_leftM,text="Tip: Headteacher and Secretary should change\ntheir default passwords on first login.",bg="#fff3cd",font=("Arial",9),justify="left").pack(fill="x",pady=5)
except Exception as _e:
  print("My Account tab error:",_e)
root.mainloop()