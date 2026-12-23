from flask_wtf import FlaskForm
from wtforms import StringField,SubmitField,SelectField
from wtforms.validators import DataRequired,ValidationError

class submit_button(FlaskForm):
    form_submit_button = SubmitField("submit")
class filter_button_disease(FlaskForm):
    disease = SelectField("diseases",
                          choices=["choose a category","Cardiology","Pulmonology","Gastroenterology","Neurology","Nephrology"],
                          validators=[DataRequired()])
class filter_button_distance(FlaskForm):
    distance = SelectField("distance", choices=["choose a distance range","50","100","150","200","250","300","350","400","450","500","550","600"],validators=[DataRequired()])
class filter_button_location(FlaskForm):
    location = SelectField("location",choices=["choose a category","Alappuzha","Ernakulam","Idukki","Kannur","Kasaragod","Kollam","Kottayam","Kozhikode","Malappuram","Palakkad","Pathanamthitta","Thiruvananthapuram","Thrissur","Kayamkulam","Parassala","Payyanur"], validators=[DataRequired()])
class hospital_inspect_form(FlaskForm):
    inspect_button = SubmitField("inspect hospital")
