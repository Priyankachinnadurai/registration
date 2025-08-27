import kivy
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label 
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.popup import Popup

import mysql.connector
from mysql.connector import Error


class RegistrationApp(App):
    def build(self):
        self.title = "Registration Form"
        layout = BoxLayout(orientation='vertical',padding=30,spacing=10)
        head_label = Label(text="Python User Registration App",font_size=26,bold=True,height=40)
        
        Name_label = Label(text="Name",font_size=18)
        self.name_input = TextInput(multiline=False,font_size=18)

        Email_label = Label(text="Email",font_size=18)
        self.Email_input = TextInput(multiline=False,font_size=18)

        password_label = Label(text="Password",font_size=18)
        self.password_input = TextInput(multiline=False,font_size=18,password=True)

        confirmpassword_label = Label(text="Confirm Password",font_size=18)
        self.confirmpassword_input = TextInput(multiline=False,font_size=18,password=True)
  
        Submit_button = Button(text='Register',font_size=18,on_press=self.register)

        #widgets
        layout.add_widget(head_label)

        layout.add_widget(Name_label)
        layout.add_widget(self.name_input)

        layout.add_widget(Email_label)
        layout.add_widget(self.Email_input)

        layout.add_widget(password_label)
        layout.add_widget(self.password_input)

        layout.add_widget(confirmpassword_label)
        layout.add_widget(self.confirmpassword_input)

        layout.add_widget(Submit_button)
        return layout
    
    
    def register(self,instance):
        name=self.name_input.text
        email=self.Email_input.text
        password=self.password_input.text
        confirmpassword=self.confirmpassword_input.text

        if name.strip() == '' or email.strip() == '' or password.strip() == '' or confirmpassword.strip()=='':
            message="Please fill in all details"

        elif password!=confirmpassword:
            message="password does not match"

        elif len(password)<6:
            message="Give atleast 6 digit password"

        else:
            try:
                conn=mysql.connector.connect(host="localhost",
                                             user="root",
                                             database="project")
                cursor=conn.cursor()
            
            
                cursor.execute("SELECT * FROM details WHERE email = %s", (email,))
                if cursor.fetchone():
                    message = "Email already registered"
                else:
                    cursor.execute( "INSERT INTO details (name, email, password,confirmpassword) VALUES (%s, %s, %s, %s)",
                        (name, email, password,confirmpassword))
                    conn.commit()
                    message = "Registration Successfull! \n Name:{} \n Email:{} ".format(name,email)
            except Error as e:
                message= f" Database error :{e}"
            finally:
                if 'conn' in locals() and conn.is_connected():
                    cursor.close()
                    conn.close()

        
        popup=Popup(title="Registration Status",content=Label(text=message),size_hint=(None,None),size=(400,200))
        popup.open()

        




if __name__ == '__main__':
    RegistrationApp().run()