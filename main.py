from pyscript import display, document

first_name = document.getElementById("first_name").value
Last_name = document.getElementById("Last_name").value


science = document.getElementById("science").value 
PE = document.getElementById("PE").value 
english = document.getElementById("english").value 
filipino = document.getElementById("filipino").value 
ICT = document.getElementById("ICT").value 
Math = document.getElementById("science").value

summary = f"""{subjects[0]}: {science:.0f}
subjects[1]:{Math:.0f}
subjects[2]:{english:.0f}
subjects[3]:{filipino:.0f}
subjects[4]:{PE:.0f}
subjects[5]:{ICT:.0f}
     


{weighted_sum = (science * 5 + math * 5 + english * 5 + filipino * 3 + ict * 2 + pe * 1)
total_units = (5 * 3) + 3 + 2 + 1
gwa = weighted_sum}

display(Name: {first_name} {last_name}', target="student_info")
display(summary, target='summary')
display(f'Your general weighted average is {gwa:.2f}', target='output'

def general_weighted_average(e):