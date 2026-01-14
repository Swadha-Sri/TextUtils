#I have created this file
from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def analyze(request):
    dtext = request.POST.get('text', 'default')
    print(dtext)

    removepunc = request.POST.get('removepunc', 'off')
    upcase = request.POST.get('upcase', 'off')
    newliner = request.POST.get('newliner', 'off')
    extraspace = request.POST.get('extraspace', 'off')

    if removepunc == "on":
        punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
        analyzed = ""
        for char in dtext:
            if char not in punctuations:
                analyzed = analyzed + char

        params = {'purpose' : 'Remove punctuation', 'analyzed_text' : analyzed}
        dtext = analyzed

    if upcase == "on":
        analyzed = ""
        for char in dtext:
            analyzed = analyzed + char.upper()

        params = {'purpose': 'Change to uppercase', 'analyzed_text': analyzed}
        dtext = analyzed

    if extraspace == 'on':
        analyzed = ""
        for index, char in enumerate(dtext):
            if not(dtext[index] == " " and dtext[index+1] == " "):
                analyzed = analyzed + char

        params = {'purpose' : 'Removed Extra Space', 'analyzed_text': analyzed}
        dtext = analyzed

    if newliner == "on":
        analyzed = ""
        for char in dtext:
            if char != "\n" and char != "\r":
                analyzed = analyzed + char
            else:
                print("no")
        print("pre", analyzed)
        params = {'purpose' : 'Removed New Lines', 'analyzed_text': analyzed}

    if removepunc != "on" and upcase != "on" and extraspace != "on" and newliner != "on":
        return HttpResponse("Select some option to perform analysis")

    return render(request, 'analyze.html', params)
