import numpy as np
import pandas as pd

#program = 'groovyyoyo'
program = 'boborroboovbrvbyyvorbbbboyoobrvrovyrrvyryoyrbooyyyvbyyorvyboyovroyvoroyyoyrvbbyyvooybyrvbobrbobvbyrbbbyyyoovyrbryoyrrovbbvybbyobryovybovryobryoyryyyyyvyyyvrbbyyobvyoyvyyyvyybbrrryybrvvbyyrrrybvbybobyyryybyyyorvryobrbryvrorrovvbrorooyrroybyrbobbyrbrbbyybvobyrybyobbbryyorbyobbbbbbvorrbrrrvryvybrybbrrbbrrryoyryorrrbrvrrybrbyorrooborrryobryvybryyroyoybyyoboboryryobvyroybyvyyorryroyyyyyrobryoyvyoovroryoooyyrooobbvyrvyyborbyyyorrorbobbovbroyyyryvbryboyoyyyoovrbrrvbyyrorvrbyyyvoyybryoybbrovyryyvobybryovyrrryyvrrbryyybbyyrroyvroboybyryboyyoryyrbyvbrvbybryboryvybvyyvooyrryyyvvyrbyoyrbyobryvbyoybvbbyrrrybovbbrybrrvybvbvorrooborbbobyrryvyvbbyyvbrbrboyrovbyyrbbryobroyyyobrvyvvyovyryrbrovvyyoyybyooryvobborbvoybyybyoyovrbyryyrrobybbyooryvoyyooyoryryoyoryyyyyrrobyvyoyyorvrobyyrvyoyooyyyrvobyyvrbbovvoyrboybbyyyyrryyorobyyrbrrbbbrrbbvybovrooyryvyoryoybryvryyboovryorobrrvyboyrovbobyyrvrobryvbyryybooorryvybvybvobyrbryrryyrby'
total_distance = 0

def get_distance(letterFrom, letterTo):
    pattern = 'roygbv'
    return ((pattern.index(letterTo)-pattern.index(letterFrom)) % len(pattern) or len(pattern))

def sort_string(s):
    order = "rvbgyo"
    return ''.join(sorted(s, key=lambda c: order.index(c)))

program = sort_string(program)
print("Sorted program: ", program)
for i in range(len(program)-1):
    #print("current waypoint is", program[i], ", with index ", i)
    current_distance = get_distance(program[i], program[i+1])
    #print("distance to next waypoint is", current_distance)
    total_distance = total_distance + current_distance
    
print("Total distance:", total_distance + get_distance('r', program[0]))