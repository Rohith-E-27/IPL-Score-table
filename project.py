teams= {
    "CSK":0,
    "MI":0,
    "RCB":0,
    "KKR":0,
    "SRH":0,
    "DC":0,
}


def record_match():
    print("\nTeams:",list(teams.keys()))
    t1 = input("Enter Team 1:").upper()
    t2 = input("Enter Team 2:").upper()
    winner = input("Enter Winner (or'Draw):").capitalize()
    
    
    if winner == "Draw":
        teams[t1]+=1
        teams[t2]+=1
    else:
        win_team=input("Who is winner? ")
        win_team=win_team.upper()
        teams[win_team]+=1
        

def show_points_table():
    print("\n---IPL Points Table---")
    sorted_table = dict(sorted(teams.items(),key=lambda x:x[1],reverse=True))
    for team,pts in sorted_table.items():
        print(f"{team}:{pts}pts")
        
        
while True:
    print("\n1.Record Match\n2.Show Points Table\n3.Exit")
    ch = input("Enter choice:") 
    if ch == "1":
        record_match() 
    elif ch == "2":
        show_points_table()
    elif ch == "3":
        break
    else:
        print("invalid choice!")  
 
 
        