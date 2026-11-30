import json

def default():
    config = {
                "PROFILE_SELECTOR": False,
                "PROFILE"         : (1050, 556),
                "LINK_FIELD"      : (316, 51),
                "MICRO"           : (682, 763),
                "CAMERA"          : (766, 760),
                "JOIN"            : (1247, 624),
                "JOINING_DELAY"   : 3*60,     #seconds
                "EARLY_QUIT"      : 1*60,    #seconds
                "TOLERANCE"       : 3/5,
            }
    return config

file = open("config.json", "w")
data = json.dumps(default())

file.write(data)