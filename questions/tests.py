from django.test import TestCase

# Create your tests here.
file1 = open("mb_payload.txt", "a")  # write mode
file1.write(f"samir \n \n")
file1.close()
print("ok working")
