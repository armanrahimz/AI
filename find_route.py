#Arman Rahimzadeh
#1001719564
import sys

#THIS IS THE PROGRAMS PRIMARY FUNCTION THAT WILL SEARCH THROUGH THE GRAPH. THIS FOLLOWS THE PSEUDOCODE CLOSELY.
def graph_search(con_array, dis_array, start, end, h_array):
    #NODE VARIABLES FOR FOLLOWING REQUIRED OUTPUT.
    nodes_popped = 0
    nodes_expanded = 0
    nodes_generated = 1
    
    #CLOSED ARRAY WILL STORE ALL NODES POPPED SO THAT SEARCH DOES NOT REPEAT
    closed = []
    #FOR THIS PROGRAMS FRINGE, I USE A TUPLE WITH 4 COMPONENT
    #fringe = [(current node name, total cost, heuristic value, array which stores the path that the node is derived from)]
    fringe = [(start, 0, 0, [])]
    
    while(True):
        #IF OUR FRINGE IS EMPTY(i.e no nodes are left to be expanded), THEN THIS WILL EXIT OUT OF THIS FUNCTION WITH THE INFORMATION WE NEED TO OUTPUT
        if not fringe:
            return None, nodes_popped, nodes_expanded, nodes_generated
        #POPPING IN ACCORDANCE TO FIFO
        current = fringe.pop(0)
        nodes_popped += 1
        #current[0] IS THE NAME SEGMENT OF OUR TUPLE. THIS CHECKS IF OUR SEARCH IS A SUCCESS
        if current[0] == end:
            return current, nodes_popped, nodes_expanded, nodes_generated
        if current[0] not in closed:
            closed.append(current[0])
            #ENTERING THIS IF STATEMENT MEANS WE GUARANTEE A NODE EXPANSION
            nodes_expanded += 1
            #BELOW WE CALL OUR NODE EXPANSION FUNCTION, AND ADD EACH SET OF EXPANDED NODES TO OUR FRINGE
            temp_fringe, nodes_generated = (expand_cur(current, con_array, dis_array, h_array, nodes_generated))
            fringe += temp_fringe
            #BELOW IS A PYTHON SORTING FUNCTION. WE ARE SORTING OUR FRINGE, BY USING A LAMBDA FUNCTION WHERE x[1] + x[3] (total cost where x[3] is heuristic value, and x[1] is distance) OF EACH x (fringe) IS OUR METRIC FOR SORTING.
            fringe = sorted(fringe, key=lambda x:(x[1] + x[2]))
            




#EXPAND NODE FUNCTION
def expand_cur(current, con_array, dis_array, h_array, nodes_generated):
    #TO MAINTAIN READABILITY, WE SPLIT OUR CITY TUPLE INTO SEGMENTS
    total_cost = current[1]
    city_name = current[0]
    #HERE, WE CREATE A COPY SO THAT EACH TIME WE EXPAND A NODE, OUR PATH STILL MAINTAINs THE CORRECT CITIES, BUT IS NOT CHANGING THE PATHS OF OTHER NODES.
    cur_path = current[3].copy()
    temp_fringe = []
    
    #BELOW IS OUR FOR LOOP THAT SORTS THROUGH OUR ARRAY OF CONNECTIONS, AND USES THE FACT THAT THE CON_ARRAY AND DIS_ARRAY (DISTANCE ARRAY) HAVE EQUAL INDICES TO
    #LINK THE CORRECT DISTANCE TO EACH CONNECTION
    for index, city_pair in enumerate(con_array):
        if city_name in city_pair:
            nodes_generated += 1
            #WE HAVE AN IF ELSE STATEMENT THAT TAKES THE TUPLE IN OUR CONNECTIONS ARRAY, AND ADDS THE OPPOSITE(city on the other side of the connection) CITY
            #TO OUR FRINGE
            if city_name == city_pair[0]:
                #WE MAINTAIN CHECKS FOR IF OUR HEURISTIC VALUE EXISTS
                if(h_array == None):
                    temp_fringe.append((city_pair[1], dis_array[index] + total_cost, 0, cur_path + ([city_name])))
                else:
                    temp_fringe.append((city_pair[1], dis_array[index] + total_cost, read_heuristic_value(h_array, city_pair[1]), cur_path + ([city_name])))
            else:
                if(h_array == None):
                    temp_fringe.append((city_pair[0], dis_array[index] + total_cost, 0, cur_path + ([city_name])))
                else:
                    temp_fringe.append((city_pair[0], dis_array[index] + total_cost, read_heuristic_value(h_array, city_pair[1]),  cur_path + ([city_name])))
    return temp_fringe, nodes_generated


#A FUNCTION THAT READS THE GRAPH FILE
def read_graph_file(fname):
    con_array = []
    dis_array = []
    file = open(fname)
    lineExp = file.readlines()
    for x in lineExp:
        if('END OF INPUT' not in x):
            #HERE IS WHERE WE CREATE OUR TUPLE FORMAT FOR OUR CITY NAMES, WHICH WE USE IN OUR GRAPH SEARCH
            temp = x.split()
            con_tuple = (temp[0], temp[1])
            con_array.append(con_tuple)
            dis_array.append(float(temp[2]))
    file.close
    return con_array, dis_array

#A FUNCTION THAT MAPS OUR CON_ARRAY TO OUR DISTANCE ARRAY
def read_distance_value(con_array, dis_array, l_city_name, r_city_name):
    for x in range(len(con_array)):
        if l_city_name in con_array[x] and r_city_name in con_array[x]:
            return dis_array[x]
        

#A FUNCTION THAT READS OUR HEURISTIC FILE
def read_heuristic_file(fname):
    h_array = []
    file = open(fname)
    lineExp = file.readlines()
    for x in lineExp:
        if('END OF INPUT' not in x):
            temp = x.split()
            h_tuple = (temp[0], float(temp[1]))
            h_array.append(h_tuple)

    file.close
    return h_array

#A FUNCTION THAT READS OUR HEURISTIC VALUE, SO THAT WE CAN ADD IT TO OUR TOTAL COST GIVEN A HEURISTIC FILE
def read_heuristic_value(h_array, city_name):
    for x in h_array:
        if city_name == x[0]:
            return x[1]



def main():
    #COMMAND LINE INPUT
    graph_file_name = sys.argv[1]
    start = sys.argv[2]
    end = sys.argv[3]
    con_array, dis_array = read_graph_file(graph_file_name)
    h_array = None
    
    #CHECK IF HEURISTIC FILE NAME EXISTS
    if(len(sys.argv) == 5):
        heuristic_file_name = sys.argv[4]
        h_array = read_heuristic_file(heuristic_file_name) 
    
    
    temp_path, nodes_popped, nodes_expanded, nodes_generated = graph_search(con_array, dis_array, start, end, h_array)
    #IF SOLUTION FAILS
    if(temp_path == None):
        print('Nodes Popped:', nodes_popped)
        print('Nodes Expanded:', nodes_expanded)
        print('Nodes Generated:',  nodes_generated)
        print('Distance: Infinity')
        print('Route: ')
        print('None')
    #IF SOLUTION SUCCEEDS
    else:
        final_path = temp_path[3] + [temp_path[0]]
        print('Nodes Popped:', nodes_popped)
        print('Nodes Expanded:', nodes_expanded)
        print('Nodes Generated:',  nodes_generated)
        print('Distance:', temp_path[1], 'km')
        print('Route: ')
        for x in range(1, len(final_path)):
            print(final_path[x-1], 'to', final_path[x] + ':', + read_distance_value(con_array, dis_array, final_path[x-1], final_path[x]), 'km')
main()
    