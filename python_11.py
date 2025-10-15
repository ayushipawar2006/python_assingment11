n=int(input("enter number of works:"))
for i in range(n):
    sh,sm,eh,em=map(int,input("enter start hour,start min,end hour,end min:").split())
    start_time=sh*60+sm
    end_time=eh*60+em
    duration_min=end_time-start_time
    duration_hr=duration_min//60
    duration_min=duration_min%60
    print("duration is:",duration_hr,"hr",duration_min,"min")