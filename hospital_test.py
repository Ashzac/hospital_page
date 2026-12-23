from flask import Flask,render_template,redirect,url_for,request
import json
from hospital_algo import haversine,sentiment_analyser
from hospital_sorting_algo import sorted_convertor
from hospital_form import filter_button_disease,filter_button_location,submit_button,filter_button_distance
app = Flask(__name__)
test_location_range_1 = {"latitude": 9.5916,"longitude":76.5222}
app.config["SECRET_KEY"] = 'eef7faa8ec0f3b4c3feeac3e82e7f741'
disease_dict={"Cardiology":0,"Pulmonology":0,"Gastroenterology":0,"Neurology":0,"Nephrology":0}
hospital_dict = [
    {
        "hospital_A": {
            "specializations": ["Pulmonology", "Cardiology", "Neurology"],
            "location": "Alappuzha",
            "location_range": {"latitude": 9.4981, "longitude": 76.3388},
            "staff": 180,
            "comments": [
                "Excellent cardiology team and very clean wards.",
                "Doctors explained everything patiently, truly grateful.",
                "Slightly crowded at the pharmacy, but overall great care."
            ]
        }
    },
    {
        "hospital_B": {
            "specializations": ["Neurology", "Cardiology"],
            "location": "Kannur",
            "location_range": {"latitude": 11.8745, "longitude": 75.3704},
            "staff": 210,
            "comments": [
                "Terrible waiting time at reception, staff was very rude.",
                "Billing took three hours with zero clarity.",
                "Doctor was decent, though the management is frustrating."
            ]
        }
    },
    {
        "hospital_C": {
            "specializations": ["Neurology", "Gastroenterology"],
            "location": "Kollam",
            "location_range": {"latitude": 8.8932, "longitude": 76.6141},
            "staff": 160,
            "comments": [
                "Average experience, nothing extraordinary.",
                "Wait time was not bad at all for a Monday morning.",
                "Clean rooms and standard diagnostic facilities."
            ]
        }
    },
    {
        "hospital_D": {
            "specializations": ["Neurology", "Nephrology", "Gastroenterology"],
            "location": "Malappuram",
            "location_range": {"latitude": 11.0732, "longitude": 76.0740},
            "staff": 240,
            "comments": [
                "Amazing nephrology unit, nurses are super attentive and kind!",
                "Fast emergency response and modern equipment.",
                "Best hospital experience we have had in Malappuram."
            ]
        }
    },
    {
        "hospital_E": {
            "specializations": ["Neurology"],
            "location": "Malappuram",
            "location_range": {"latitude": 11.1200, "longitude": 76.1200},
            "staff": 95,
            "comments": [
                "Very poorly maintained washrooms and noisy corridors.",
                "Overpriced tests and careless attitude from front desk.",
                "Would not recommend unless there is no other choice."
            ]
        }
    },
    {
        "hospital_F": {
            "specializations": ["Neurology", "Cardiology"],
            "location": "Pathanamthitta",
            "location_range": {"latitude": 9.2648, "longitude": 76.7870},
            "staff": 140,
            "comments": [
                "Peaceful environment and helpful nursing staff.",
                "Doctors are very knowledgeable and compassionate."
            ]
        }
    },
    {
        "hospital_G": {
            "specializations": ["Cardiology"],
            "location": "Thiruvananthapuram",
            "location_range": {"latitude": 8.5241, "longitude": 76.9366},
            "staff": 300,
            "comments": [
                "World-class cardiac care! Saved my father's life.",
                "Highly efficient ICU and very supportive doctors.",
                "Parking is a bit tight, but medical service is top-notch."
            ]
        }
    },
    {
        "hospital_H": {
            "specializations": ["Gastroenterology"],
            "location": "Thiruvananthapuram",
            "location_range": {"latitude": 8.5580, "longitude": 76.8810},
            "staff": 175,
            "comments": [
                "Misdiagnosed initially and wasted two days.",
                "Long delays for endoscopy reports, very disappointing.",
                "Doctor was polite, which was the only good part."
            ]
        }
    },
    {
        "hospital_I": {
            "specializations": ["Pulmonology"],
            "location": "Wayanad",
            "location_range": {"latitude": 11.6854, "longitude": 76.1320},
            "staff": 110,
            "comments": [
                "Good pulmonology consultation, very affordable.",
                "Staff was welcoming and guided us through every step."
            ]
        }
    },
    {
        "hospital_J": {
            "specializations": ["Neurology", "Nephrology"],
            "location": "Thrissur",
            "location_range": {"latitude": 10.5276, "longitude": 76.2144},
            "staff": 225,
            "comments": [
                "Very organized outpatient department and friendly doctors.",
                "Lab results arrived right on time, great service!",
                "Neat, hygienic, and well-managed facility."
            ]
        }
    },
    {
        "hospital_K": {
            "specializations": ["Nephrology"],
            "location": "Ernakulam",
            "location_range": {"latitude": 9.9816, "longitude": 76.2999},
            "staff": 280,
            "comments": [
                "Dialysis center is spotless and staff is super caring.",
                "A bit expensive, but worth it for the quality of treatment.",
                "Zero confusion at discharge, smooth process."
            ]
        }
    },
    {
        "hospital_L": {
            "specializations": ["Cardiology", "Neurology"],
            "location": "Kasaragod",
            "location_range": {"latitude": 12.4996, "longitude": 74.9869},
            "staff": 195,
            "comments": [
                "Reliable emergency care and attentive doctors.",
                "Consultation was quick and the pharmacy had all medicines."
            ]
        }
    },
    {
        "hospital_M": {
            "specializations": ["Pulmonology", "Nephrology"],
            "location": "Kanhangad",
            "location_range": {"latitude": 12.3315, "longitude": 75.0915},
            "staff": 130,
            "comments": [
                "Worst experience ever, nobody answers the inquiry desk.",
                "AC was broken in the waiting area and staff ignored complaints."
            ]
        }
    },
    {
        "hospital_N": {
            "specializations": ["Cardiology", "Gastroenterology", "Neurology"],
            "location": "Kozhikode",
            "location_range": {"latitude": 11.2588, "longitude": 75.7804},
            "staff": 310,
            "comments": [
                "Outstanding multi-specialty hospital with brilliant specialists!",
                "Very impressed by the cleanliness and polite security staff.",
                "Quick scanning and accurate diagnosis."
            ]
        }
    },
    {
        "hospital_O": {
            "specializations": ["Pulmonology", "Cardiology"],
            "location": "Palakkad",
            "location_range": {"latitude": 10.7867, "longitude": 76.6548},
            "staff": 205,
            "comments": [
                "Routine checkup went smoothly.",
                "Not bad, though token numbers move slowly after lunch."
            ]
        }
    },
    {
        "hospital_P": {
            "specializations": ["Neurology", "Pulmonology"],
            "location": "Idukki",
            "location_range": {"latitude": 9.8497, "longitude": 76.9720},
            "staff": 120,
            "comments": [
                "Lifesaver in the high range! Very dedicated doctors.",
                "Limited advanced machines, but staff tries their absolute best."
            ]
        }
    },
    {
        "hospital_Q": {
            "specializations": ["Cardiology", "Nephrology", "Neurology"],
            "location": "Kottayam",
            "location_range": {"latitude": 9.5916, "longitude": 76.5222},
            "staff": 265,
            "comments": [
                "Top-tier doctors and very transparent billing.",
                "Nurses checked on us regularly, felt very safe here.",
                "Highly recommended for neurology consultations."
            ]
        }
    },
    {
        "hospital_R": {
            "specializations": ["Gastroenterology", "Pulmonology"],
            "location": "Kayamkulam",
            "location_range": {"latitude": 9.1748, "longitude": 76.5013},
            "staff": 150,
            "comments": [
                "Rude nursing staff at night shift and dirty bedsheets.",
                "Never going back to this place again."
            ]
        }
    },
    {
        "hospital_S": {
            "specializations": ["Cardiology", "Gastroenterology"],
            "location": "Parassala",
            "location_range": {"latitude": 8.3389, "longitude": 77.1511},
            "staff": 135,
            "comments": [
                "Friendly local hospital with reasonable fees.",
                "Doctor listened carefully and did not prescribe unnecessary tests."
            ]
        }
    },
    {
        "hospital_T": {
            "specializations": ["Nephrology", "Pulmonology"],
            "location": "Payyanur",
            "location_range": {"latitude": 12.0968, "longitude": 75.2036},
            "staff": 145,
            "comments": [
                "Decent facility for basic consultations.",
                "Waiting lounge is cramped, but the doctors are good."
            ]
        }
    }
]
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
