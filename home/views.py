from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
import random
from django.http import JsonResponse
import math

# Create your views here.
def letters():
    return ["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]

def symbolsfn():
    return ["~","!","@","#","$","%","^","&","*","(",")","_","-","=","+","<",">",".","/","?",";",":","[","]","{","}"]


def nums():
    return list(range(0,10)) *2

def small():
    smletters =[]
    for i in letters():
        smletters.append(i.lower())
    return smletters


@csrf_exempt
def index(request):
    truethcheck = "true"
    if request.method == "POST":
        numbers= (truethcheck ==request.POST['numbers']).real
        uppercase  = (truethcheck ==request.POST['uppercase']).real
        lowercase = (truethcheck ==request.POST['lowercase']).real
        symbols = (truethcheck ==request.POST['symbols']).real
        try:
            length= int(request.POST['length'])
        except:
            length = 5
        count_true = [numbers,uppercase,lowercase,symbols].count(True)
        #if the user doest select anything; make all checked!
        if count_true == 0:
            count_true = 1
            numbers = 1 
            uppercase = 1
            lowercase = 1
            symbols = 1
        def passgen(length,uppercase,lowercase,numbers,symbols):
            passcode1 = random.sample(letters(),math.ceil(int(uppercase)/count_true*length)) +  random.sample(symbolsfn(),math.ceil(int(symbols)/count_true*length))+ random.sample(nums(),math.ceil(int(numbers)/count_true*length))+random.sample(small(),math.ceil(int(lowercase)/count_true*length))

            # passcode1 = random.sample(letters(),1) +  random.sample(symbolsfn(),3)+ random.sample(nums(),2)+random.sample(small(),2)
            # passcode2 = random.sample(letters(),3) +  random.sample(symbolsfn(),6)+ random.sample(nums(),5) + random.sample(small(),3)
            # passcode3 = random.sample(letters(),4) +  random.sample(symbolsfn(),9)+ random.sample(nums(),8)+random.sample(letters(),4)+ random.sample(small(),2) +  random.sample(symbolsfn(),9)+ random.sample(nums(),8)+random.sample(small(),2)
            # if length <5:
            #     return "Password can not be less than 5"
            # elif length <8:
            #     return "%s" % ','.join(map(str,random.sample(passcode1,length))).replace(',',"")
            # elif length < 11:
            #     return "%s" % ','.join(map(str,random.sample(passcode2,length))).replace(',',"")
            # elif length >=11 and length <= 15:
            #     return "%s" % ','.join(map(str,random.sample(passcode3,length))).replace(',',"")
            # elif length > 15:
            #     return "Enter a number less than 12"
                
            # passwordgenerated = password(length)
            # print(passwordgenerated)
            try:
                return "%s" % ','.join(map(str,random.sample(passcode1,length))).replace(',',"")
            except:
                return "%s" % ','.join(map(str,random.sample(passcode1*2,length))).replace(',',"")
            # return passcode1
        set_password= passgen(length,uppercase,lowercase,numbers,symbols) or None
        # print(count_true)
        # print(numbers,uppercase,lowercase,symbols)
        # print(type(numbers))
        return JsonResponse({"data": set_password}, status=200)
    return render(request,'index.html')



