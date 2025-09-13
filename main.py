from pyscript import document, display



def compute_average(e): # we put e here for event handling
    num1 = float(document.getElementById("input1").value)
    num2 = float(document.getElementById("input2").value)
    average = (num1 + num2) // 2  # average calculation
    if average < 75:
        result = f"Average: {average} - haha imagine failing"
    else:
        result = f"Average: {average} - okay smart ahh you pass"
    display(result, target="output1")