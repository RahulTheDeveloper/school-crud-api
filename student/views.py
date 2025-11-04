from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Student
from rest_framework import status
from .serializers import PostSerializers,PatchSerializers,ListSerializers




class ListAPIView(APIView):
    def get(self, request, pk=None):
        if pk is not None:  
            stu = Student.objects.get(id=pk)
            serializer = ListSerializers(stu)
            return Response(serializer.data)
        else:  
            stu = Student.objects.all()
            serializer = ListSerializers(stu, many=True)
            return Response(serializer.data)

    
    
    
class CategoryAPIView(APIView):
    def post(self,request):
        print(request.data)
        serializer = PostSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg': "Data CREATED"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

    def patch(self,request,pk=None):
        stu = Student.objects.get(id=pk)
        print(stu)
        serializer = PatchSerializers(stu,data = request.data,partial = True)
        print(serializer)
        print(request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'msg':'Partial Updated!!'})
        return Response(serializer.errors,status= status.HTTP_400_BAD_REQUEST)
    

    
class DeleteProduct(APIView):
    def delete(self,request,pk=None):
        stu = Student.objects.get(id=pk)
        stu.delete()
        return Response({'msg':'Data Deleted'})
  
   
      



    
   






  

   

