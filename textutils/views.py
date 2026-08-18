#from django.http import HttpResponse
from django.shortcuts import render
def index(request):
   return render(request,'index.html')
def analyze(request):
    #get the text
    djtext=request.GET.get('text','off')
    #check checkbox values
    removepunc=request.GET.get('removepunc','off')
    uppercase=request.GET.get('uppercase','off')
    newlineremover=request.GET.get('newlineremover','off')
    extraspaceremover=request.GET.get('extraspaceremover','off')
    charcount=request.GET.get('charcount','off')
    analyzed=djtext
    if removepunc == "on":
        punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''

        temp = ""

        for char in analyzed:
            if char not in punctuations:
                temp = temp + char

        analyzed = temp

        # 2. Convert to Uppercase
    if uppercase == "on":
        analyzed = analyzed.upper()

        # 3. Remove New Lines
    if newlineremover == "on":
        analyzed = analyzed.replace("\n", "")
        analyzed = analyzed.replace("\r", "")

        # 4. Remove Extra Spaces
    if extraspaceremover == "on":
        temp = ""

        for i, char in enumerate(analyzed):
            if not (char == " " and i < len(analyzed) - 1 and analyzed[i + 1] == " "):
                temp = temp + char

        analyzed = temp

        # 5. Character Count
    if charcount == "on":
        char_count = len(analyzed)
    else:
        char_count = ""

        # Send result to template
    params = {
        'purpose': 'Text Analysis',
        'analyzed_text': analyzed,
        'char_count': char_count
    }

    return render(request, 'analyze.html', params)


    #check with checkbox on

    # if removepunc == "on":
    #     #analyzed=djtext.lower()
    #     punctuations='''.?!,;:—-( )[ ]{ }'"/<>\&*#@%^~_'''
    #     analyzed = ""
    #     for char in djtext:
    #         if char not in punctuations:
    #             analyzed = analyzed + char
    #     params={'purpose': 'Removed Punctuations','analyzed_text': analyzed}
    #     # analyze the text
    #     return render(request,'analyze.html',params)
    # elif uppercase == "on":
    #     analyzed = ""
    #     for char in djtext:
    #         analyzed = analyzed + char.upper()
    #     params = {'purpose': 'changed to uppercase', 'analyzed_text': analyzed}
    #     # analyze the text
    #     return render(request, 'analyze.html', params)
    # elif newlineremover == "on":
    #     analyzed=""
    #     for char in djtext:
    #         if char != "\n":
    #             analyzed = analyzed + char
    #     params = {'purpose': 'New Line Removed', 'analyzed_text': analyzed}
    #     # analyze the text
    #     return render(request, 'analyze.html', params)
    # elif extraspaceremover == "on":
    #     analyzed= ""
    #     for i,char in enumerate(djtext):
    #         if i == len(djtext) - 1 or not (djtext[i] == " " and djtext[i+1] == " "):
    #             analyzed = analyzed + char
    #     params = {'purpose': 'Extraspace Removed', 'analyzed_text': analyzed}
    #     # analyze the text
    #     return render(request, 'analyze.html', params)
    # elif charcount == "on":
    #     analyzed = len(djtext)
    #     params = {'purpose': 'Char count ', 'analyzed_text': analyzed}
    #     # # analyze the text
    #     return render(request, 'analyze.html', params)
    # else:
    #     return HttpResponse("Error")

# def capfirst(request):
#     return HttpResponse("Capitalize first")
#
