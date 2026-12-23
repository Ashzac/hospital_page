from flask import Flask,render_template,redirect,url_for,request
import json
from hospital_dummy_data import hospital_dict
from hospital_algo import haversine,sentiment_analyser
from hospital_sorting_algo import sorted_convertor
from hospital_form import filter_button_disease,filter_button_location,submit_button,filter_button_distance
app = Flask(__name__)
test_location_range_1 = {"latitude": 9.5916,"longitude":76.5222}
app.config["SECRET_KEY"] = 'eef7faa8ec0f3b4c3feeac3e82e7f741'
disease_dict={"Cardiology":0,"Pulmonology":0,"Gastroenterology":0,"Neurology":0,"Nephrology":0}
hospital_keys = {}
for item_hos in hospital_dict:
    for hospital in item_hos.keys():
        hospital_keys.update({hospital:""})
for item_km in hospital_dict:
    for hospital in item_km:
            distance_element = {"latitude":item_km[hospital]["location_range"]["latitude"],"longitude":item_km[hospital]["location_range"]["longitude"],"km":haversine(test_location_range_1["latitude"],test_location_range_1["longitude"],item_km[hospital]["location_range"]["latitude"],item_km[hospital]["location_range"]["longitude"])}
            hospital_keys[hospital] = distance_element 
hospital_comment ={}
for item_h in hospital_dict:
    for hospital in item_h.keys():
        hospital_comment.update({hospital:""})
for item_comment in hospital_dict:
        for hospital in item_comment:
            comment_value = sentiment_analyser(item_comment[hospital]["comments"])
            hospital_comment[hospital] = comment_value
disease_wise_dict = []
district_wise_dict = []
distance_wise_dict = []
comment_grade_list = []
disease_choices = ""
location_choices = ""
distance_choice = 0
@app.route('/main_page',methods=["GET","POST"])
def hospital_main_page():
    global disease_wise_dict,district_wise_dict,distance_wise_dict,comment_grade_list
    global disease_choices,location_choices,distance_choice
    submit_choice_button = submit_button()
    disease_button_form = filter_button_disease() 
    location_button_form = filter_button_location()
    distance_button_form = filter_button_distance()
    if submit_choice_button.validate_on_submit():
        district_wise_dict=[]
        disease_wise_dict=[]
        distance_wise_dict = []
        disease_choices = disease_button_form.disease.data
        location_choices = location_button_form.location.data
        distance_choice = distance_button_form.distance.data
        if location_choices != "choose a category" and disease_choices == "choose a category" and distance_choice == "choose a distance range":
            for item in hospital_dict:
                for hospital in item:
                    if item[hospital]["location"] == location_choices:
                        district_wise_dict.append([hospital,item[hospital]["location"]])
        elif location_choices == "choose a category" and disease_choices != "choose a category" and distance_choice == "choose a distance range":
            for item in hospital_dict:
                for hospital in item:
                    for disease in item[hospital]["specializations"]:
                        if disease == disease_choices:
                            disease_wise_dict.append([hospital,item[hospital]["specializations"]])
        elif location_choices == "choose a category" and disease_choices == "choose a category" and distance_choice != "choose a distance range":
            for item in hospital_dict:
                for hospital in item:
                        for hosp in hospital_keys:
                            if hospital_keys[hosp]["km"]<=float(distance_choice) and hospital_keys[hosp]["km"]>(float(distance_choice)-50)and hospital_keys[hosp]["latitude"] == item[hospital]["location_range"]["latitude"] and hospital_keys[hosp]["longitude"]==item[hospital]["location_range"]["longitude"]:
                                distance_wise_dict.append([hospital,hospital_keys[hosp]["km"]])
        elif location_choices!="choose a category" and disease_choices!="choose a category" and distance_choice == "choose a distance range":
            for item in hospital_dict:
                            for hospital in item:
                                if item[hospital]["location"] == location_choices:
                                    district_wise_dict.append([hospital,item[hospital]["location"]])
            for item in hospital_dict:
                            for hospital in item:
                                for disease in item[hospital]["specializations"]:
                                    if disease == disease_choices:
                                        disease_wise_dict.append([hospital,item[hospital]["specializations"]])
        elif location_choices=="choose a category" and disease_choices!="choose a category" and distance_choice != "choose a distance range":
                    for item in hospital_dict:
                                    for hospital in item:
                                        for disease in item[hospital]["specializations"]:
                                            if disease == disease_choices:
                                                disease_wise_dict.append([hospital,item[hospital]["specializations"]])
                    for item in hospital_dict:
                                    for hospital in item:
                                            for hosp in hospital_keys:
                                                if hospital_keys[hosp]["km"]<=float(distance_choice) and hospital_keys[hosp]["km"]>(float(distance_choice)-50)and hospital_keys[hosp]["latitude"] == item[hospital]["location_range"]["latitude"] and hospital_keys[hosp]["longitude"]==item[hospital]["location_range"]["longitude"]:
                                                    distance_wise_dict.append([hospital,hospital_keys[hosp]["km"]])
        elif location_choices!="choose a category" and disease_choices=="choose a category" and distance_choice != "choose a distance range":
                            for item in hospital_dict:
                                            for hospital in item:
                                                if item[hospital]["location"] == location_choices:
                                                    district_wise_dict.append([hospital,item[hospital]["location"]])
                            for item in hospital_dict:
                                            for hospital in item:
                                                    for hosp in hospital_keys:
                                                        if hospital_keys[hosp]["km"]<=float(distance_choice) and hospital_keys[hosp]["km"]>(float(distance_choice)-50)and hospital_keys[hosp]["latitude"] == item[hospital]["location_range"]["latitude"] and hospital_keys[hosp]["longitude"]==item[hospital]["location_range"]["longitude"]:
                                                            distance_wise_dict.append([hospital,hospital_keys[hosp]["km"]])
        elif location_choices!="choose a category" and disease_choices!="choose a category" and distance_choice != "choose a distance range":
                                    for item in hospital_dict:
                                                    for hospital in item:
                                                        if item[hospital]["location"] == location_choices:
                                                            district_wise_dict.append([hospital,item[hospital]["location"]])
                                    for item in hospital_dict:
                                                                        for hospital in item:
                                                                            for disease in item[hospital]["specializations"]:
                                                                                if disease == disease_choices:
                                                                                    disease_wise_dict.append([hospital,item[hospital]["specializations"]])
                                    for item in hospital_dict:
                                                    for hospital in item:
                                                            for hosp in hospital_keys:
                                                                if hospital_keys[hosp]["km"]<=float(distance_choice) and hospital_keys[hosp]["km"]>(float(distance_choice)-50)and hospital_keys[hosp]["latitude"] == item[hospital]["location_range"]["latitude"] and hospital_keys[hosp]["longitude"]==item[hospital]["location_range"]["longitude"]:
                                                                        distance_wise_dict.append([hospital,hospital_keys[hosp]["km"]])
        return redirect(url_for('hospital_main_page',disease_wise_dict = json.dumps(disease_wise_dict),district_wise_dict = json.dumps(district_wise_dict),disease_choices = disease_choices,distance_wise_dict = json.dumps(distance_wise_dict),distance_choice = distance_choice,location_choices = location_choices))
    #location_button = filter_button_location()
    disease_wise_dict = json.loads(request.args.get('disease_wise_dict','[]'))
    district_wise_dict =json.loads(request.args.get('district_wise_dict','[]'))
    disease_choices = request.args.get('disease_choices')
    distance_choice = request.args.get('distance_choice')
    location_choices = request.args.get('location_choices')
    distance_wise_dict = json.loads(request.args.get('distance_wise_dict','[]'))
    comment_grade_list = request.args.getlist('comment_grade_list','[]')
    specific_set = distance_wise_dict+disease_wise_dict+district_wise_dict
    comment_set = set(x[0] for x in specific_set)
    comment_grade_list = []
    for c in comment_set:
        if c in hospital_comment:
            comment_grade_list.append([c,hospital_comment[c]])
    new_results = sorted_convertor(disease_wise_dict,district_wise_dict,distance_wise_dict,comment_grade_list)
    new_district_wise_dict = new_results[1]
    new_disease_wise_dict = new_results[0]
    new_distance_wise_dict = new_results[2]
    new_comment_grade_list = new_results[3]
    new_list = new_disease_wise_dict+new_district_wise_dict+new_distance_wise_dict
    filtered_list = list(dict.fromkeys(x[0] for x in new_list))
    return render_template('hospital_page.html',disease_button_form = disease_button_form,hospital_dict = hospital_dict,submit_choice_button = submit_choice_button,location_button_form = location_button_form,disease_wise_dict = new_disease_wise_dict,district_wise_dict = new_district_wise_dict,disease_choices = disease_choices,distance_button_form = distance_button_form,distance_wise_dict = new_distance_wise_dict,comment_grade_list = new_comment_grade_list,filtered_list = filtered_list,check_distance_dict = distance_wise_dict)
