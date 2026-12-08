with open("christchurch_sunshine.csv", "r", encoding="utf-8") as infile:
    lines = infile.readlines()

first_row = 1
with open("sunshine_output.csv", "w", encoding="utf-8") as outfile:
    outfile.write("month,day,sunshine_hours\n")
    for line in lines[first_row:]:
        if line.strip() == "":
            break
        fields = line.strip().split(",")
        date = fields[1]
        month = int(date[4:6])
        day = int(date[6:8])
        sunshine = float(fields[3])
        outfile.write(f"{month},{day},{sunshine: .3f}\n")