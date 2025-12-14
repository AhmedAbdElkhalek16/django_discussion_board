from django.shortcuts import render,get_object_or_404,redirect
from django.http import Http404, HttpResponse
from django.contrib.auth.models import User
from .models import Board,Topic,Post
from .forms import NewTopicForm
# Create your views here.


def home(request):
    
    boards=Board.objects.all()
    # boards_name = []
    
    # for board in boards:
    #     boards_name.append(board.name)
        
    # print(boards_name)
    
    # response_html='<br>'.join(boards_name)
    # return HttpResponse(response_html)
    ################################
    return render(request,'home.html',{'boards':boards})



def board_topic(request,board_id):
    # try:
        
    #     board=Board.objects.get(pk=board_id)
    # except Board.DoesNotExist:
    #     raise Http404
    board=get_object_or_404(Board,pk=board_id)
    
    return render(request,'topic.html',{'board':board})

def new_topic(request,board_id):
    
    board=get_object_or_404(Board,pk=board_id)
    # if request.method=='POST':
        
    #     subject=request.POST['subject']
    #     message=request.POST['message']
    #     # print(subject, message)
    #     user=User.objects.first()
    #     topic=Topic.objects.create(
    #         subject=subject,
    #         board=board,
    #         created_by=user
    #     )
    #     post=Post.objects.create(
    #         message=message,
    #         topic=topic,
    #         created_by=user
    #     )
    #     return redirect('board_topic',board_id=board.pk)
    ######################################################
    
    user=User.objects.first()
    if request.method=='POST':
        form=NewTopicForm(request.POST)
        if form.is_valid():
            topic=form.save(commit=False)
            topic.board=board
            topic.created_by=user
            topic.save()
            
            post=Post.objects.create(
                message=form.cleaned_data.get('message'),
                created_by=user,
                topic=topic
            )
            return redirect('board_topic',board_id=board.pk)
    else:
        form=NewTopicForm()

    
    return render(request,'new_topic.html',{'board':board,'form':form})


def about(request):
    
    return HttpResponse(request,"my name ahmed")

    


