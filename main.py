import smtplib as s

ob = s.SMTP("smtp.gmail.com", 587)
ob.echo()
ob.starttls()
ob.login('', '')
subject = ""
body = ""
message = ""
listadd = ["",
           ""]
ob.sendmail('', listadd, message)
print("send mail")
ob.quit()