from pyscript import display, document


def intrams_checker(e):
    document.getElementById('output').innerHTML = ' '
    document.getElementById('image').innerHTML = ' '
    
    registration = document.querySelector('input[name="registration"]:checked').value
    clearance = document.querySelector('input[name="clearance"]:checked').value
    grade_level = int(document.getElementById('level').value)
    section = document.getElementById('section').value

    # Check eligibility conditions
    if registration != 'registered':
        display('Not eligible: student is not registered for Intrams. Ask your PE teacher regarding the online registration.', target='output')

    elif clearance != 'cleared':
        display('Not eligible: medical clearance required. Go to the clinic and secure your clearance.', target='output')

    elif grade_level < 7 or grade_level > 10:
        display('Not eligible: only students from Grades 7–10 can join the Intramurals.', target='output')

    else:
        # Student is eligible → assign section
        if section == 'emerald':
            display('Congratulations! You are part of the Red Bulldogs!', target='output')
            document.getElementById("image").innerHTML = \
            '<img src="red bulldogs.jpg" class="img-fluid rounded mt-3" width="250">'
        elif section == 'ruby':
            display('Congratulations! You are part of the Blue Bears!', target='output')
            document.getElementById("image").innerHTML = \
            '<img src="blue bears.jpg" class="img-fluid rounded mt-3" width="250">'

        elif section == 'sapphire':
            display('Congratulations! You are part of the Yellow Tigers!', target='output')
            document.getElementById("image").innerHTML = \
            '<img src="yellow tigers.jpg" class="img-fluid rounded mt-3" width="250">'

        else:
            display('Congratulations! You are part of the Green Hornets!', target='output')
            document.getElementById("image").innerHTML = \
            '<img src="green hornets.jpg" class="img-fluid rounded mt-3" width="250">'
