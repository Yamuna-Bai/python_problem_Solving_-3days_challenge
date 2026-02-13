import streamlit  as st
st.title("Password Generator")
password = st.text_input("Enter your password")
if st.button("Generate"):
    if password=="":
        st.error("Please enter a password")
    elif len(password)<=8:
        st.error("Password must be at least 8 characters long")
    elif password[4] not in "1234":
        st.error("The 5th character must be a digit between 1 and 5")
    elif not password.isalnum():   
        st.error("Password must be alphanumeric")
    else :
        has_upper = any(c.isupper() for c in password)
        has_lower = any(c.islower() for c in password)
            
        if not (has_upper and has_lower):
            st.error("Password must contain at least one uppercase and lowercase letter")
        else:
            encryption_password = password.replace('a','B').replace('A','@').replace('b','1').replace('0','O')
            st.success(f"Your encrypted password is: {encryption_password}")