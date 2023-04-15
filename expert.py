from flask import *
from database import *
import uuid

expert=Blueprint('expert',__name__)

@expert.route('/expert_home')
def expert_home():
	return render_template("experthome.html")


@expert.route('/expert_enquiry',methods=['post','get'])
def expert_enquiry():
	data={}
	q="SELECT * FROM `enquiry` INNER JOIN `farmers` USING(farmer_id)"
	res=select(q)
	data['enquiry']=res

	if 'id' in request.args:
		id=request.args['id']
		des=request.args['des']
		data['des']=des

	if 'reply' in request.form:
		txt=request.form['txt']
		q="update enquiry set reply='%s' where enquiry_id='%s'"%(txt,id)
		update(q)
		flash("reply updated.....")
		return redirect(url_for("expert.expert_enquiry"))

	return render_template("expert_view_enquiry.html",data=data)