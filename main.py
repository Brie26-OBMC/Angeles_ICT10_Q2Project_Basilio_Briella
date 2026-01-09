from pyscript import document, display

def Calculate (event=None):

    Fname = document.getElementById("Fname")
    Lname = document.getElementById("Lname")
    G_Sci = document.getElementById("G_Sci")
    G_Eng = document.getElementById("G_Eng")
    G_ICT = document.getElementById("G_ICT")
    G_Math = document.getElementById("G_Math")
    G_Fil = document.getElementById("G_Fil")
    G_PE = document.getElementById("G_PE")
    Units = [1, 2, 3, 4, 5]
    
    Grades = (float(G_Sci.value) * Units[4] +
           float(G_Eng.value) * Units[4] +
           float(G_ICT.value) * Units[1] +
           float(G_Math.value) * Units[4] +
           float(G_Fil.value) * Units[3] +
           float(G_PE.value) * Units[1]
           ) / (Units[4] + Units[4] + Units[4] 
           + Units[1] + Units[1] + Units[3])


    display(f"Name: {Fname.value} {Lname.value}", target="OutputN")
    display(f"Science: {G_Sci.value}", target="Output1")
    display(f"English: {G_Eng.value}", target="Output2")
    display(f"ICT: {G_ICT.value}", target="Output3")
    display(f"Math: {G_Math.value}", target="Output4")
    display(f"Fil: {G_Fil.value}", target="Output5")
    display(f"PE: {G_PE.value}", target="Output6")
    display(f"Your GWA is: {Grades}", target="Output7")