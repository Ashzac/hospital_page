import hospital_algo
def sorted_convertor(disease_wise_dict_import,district_wise_dict_import,distance_wise_dict_import,comment_grade_list_import):
    hos_1_item_list = []
    hos_2_item_list = []
    common_dict_disease = []
    common_dict_district = []
    for item_dist in district_wise_dict_import:
        hos_1_item_list.append(item_dist)
    for item_dise in disease_wise_dict_import:
        hos_2_item_list.append(item_dise)
    for item_1 in hos_1_item_list:
        for item_2 in hos_2_item_list:
            if item_1[0]==item_2[0]:
                common_dict_disease.append(item_2)  
                common_dict_district.append(item_1)
                hos_1_item_list.remove(item_1)
                hos_2_item_list.remove(item_2)
    new_rating_list = []
    for hos in comment_grade_list_import:
        new_rating = hospital_algo.analyser_to_rating(hos[1])
        new_rating_list.append([hos[0],new_rating])    
    new_disease_dict = common_dict_disease+disease_wise_dict_import
    new_district_dict = common_dict_district+district_wise_dict_import
    new_distance_dict = sorted(distance_wise_dict_import,key=lambda x:x[1])
    new_comment_rating = sorted(new_rating_list, key=lambda x:x[1],reverse=True)
    return (new_disease_dict,new_district_dict,new_distance_dict,new_comment_rating)
