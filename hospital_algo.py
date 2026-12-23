import math
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
# haversine equation for calculating the km
def haversine(lat1, lon1, lat2, lon2):
    # distance between latitudes
    # and longitudes
    dLat = (lat2 - lat1) * math.pi / 180.0
    dLon = (lon2 - lon1) * math.pi / 180.0

    # convert to radians
    lat1 = (lat1) * math.pi / 180.0
    lat2 = (lat2) * math.pi / 180.0

    # apply formulae
    a = (pow(math.sin(dLat / 2), 2) + 
         pow(math.sin(dLon / 2), 2) * 
             math.cos(lat1) * math.cos(lat2));
    rad = 6371
    c = 2 * math.asin(math.sqrt(a))
    return rad * c
def sentiment_analyser(hospital_comment):
    analyzer = SentimentIntensityAnalyzer()
    result_dict = analyzer.polarity_scores(hospital_comment)
    return result_dict["compound"]
def analyser_to_rating(hospital_comment_score):
    #changing [-1,1] rating to [1,5]
    new_rated_score = round(((hospital_comment_score+1)/2)*4+1,1)
    return new_rated_score