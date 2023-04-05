from flask import *
from database import *

public=Blueprint('public',__name__)

@public.route('/')
def index():

	return render_template("index.html")


@public.route('/login',methods=['get','post'])
def login():
	if "login" in request.form:
		uname=request.form['username']
		pwd=request.form['password']
		print(uname,pwd)
		q="select * from login where username='%s' and password='%s'"%(uname,pwd)
		res=select(q)
		print(res)
		if res:
			lid=res[0]['login_id']
			session['lid']=lid
			print(session['lid'])
			if res[0]['usertype']=="admin":
				return redirect(url_for('admin.admin_home'))
			elif res[0]['usertype']=="agricultureofficers":
				q="select * from agricultureofficers where login_id='%s'"%(session['lid'])
				r=select(q)
				if r:
					session['oid']=r[0]['officer_id']
					print('ssssssssssssssssss',session['oid'])
				return redirect(url_for('officer.officer_home'))
			elif res[0]['usertype']=="agri_expert":
				q1="select * from expert where login_id='%s'"%(session['lid'])
				r1=select(q1)
				if r1:
					session['eid']=r1[0]['expert_id']
					print('ssssssssssssssssss',session['eid'])
				return redirect(url_for('expert.expert_home'))
	return render_template("login.html")
