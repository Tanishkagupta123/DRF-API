from django.shortcuts import render
from django.contrib.auth.models import User
from .serializers import UserSerializer
from rest_framework import viewsets
from rest_framework.authentication import SessionAuthentication, BasicAuthentication
from rest_framework.permissions import IsAuthenticated,IsAdminUser


# Create your views here.

class UserViewSet(viewsets.ModelViewSet):
    # # object-level authentication
    # authentication_classes = [SessionAuthentication, BasicAuthentication]

    # object-level permission
    # permission_classes = [IsAuthenticated]
    permission_classes = [IsAdminUser]


    queryset = User.objects.all()
    serializer_class = UserSerializer


# from .models import Employee
# from .serializers import EmployeeSerializer
# from django.http import Http404
# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework import status


# class List(APIView):
#     """
#     List all snippets, or create a new snippet.
#     """

#     def get(self, request, format=None):
#         snippets = Employee.objects.all()
#         serializer = EmployeeSerializer(snippets, many=True)
#         return Response(serializer.data)

#     def post(self, request, format=None):
#         serializer = EmployeeSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# class Detail(APIView):
#     """
#     Retrieve, update or delete a snippet instance.
#     """

#     def get_object(self, pk):
#         try:
#             return Employee.objects.get(pk=pk)
#         except Employee.DoesNotExist:
#             raise Http404

#     def get(self, request, pk, format=None):
#         snippet = self.get_object(pk)
#         serializer = EmployeeSerializer(snippet)
#         return Response(serializer.data)

#     def put(self, request, pk, format=None):
#         snippet = self.get_object(pk)
#         serializer = EmployeeSerializer(snippet, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     def patch(self, request, pk, format=None):
#         snippet = self.get_object(pk)
#         serializer = EmployeeSerializer(snippet, data=request.data,partial=True)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#     def delete(self, request, pk, format=None):
#         snippet = self.get_object(pk)
#         snippet.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)


# # function based views
# from rest_framework.decorators import api_view

# @api_view(['GET','POST'])
# def list(request):
#     if request.method=='POST':
#         serializer = EmployeeSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     snippets = Employee.objects.all()
#     serializer = EmployeeSerializer(snippets, many=True)
#     return Response(serializer.data)

# @api_view(['GET','PUT','PATCH','DELETE'])
# def detail(request,pk):
#     data = Employee.objects.filter(id=pk)
#     if data:
#         if request.method=="PUT":
#             snippet = Employee.objects.get(id=pk)
#             serializer = EmployeeSerializer(snippet, data=request.data)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response(serializer.data)
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
#         elif request.method=="PATCH":
#             snippet = Employee.objects.get(id=pk)
#             serializer = EmployeeSerializer(snippet, data=request.data,partial=True)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response(serializer.data)
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
#         elif request.method=="DELETE":
#             snippet = Employee.objects.get(id=pk)
#             snippet.delete()
#             return Response(status=status.HTTP_204_NO_CONTENT)
        
#         snippet = Employee.objects.get(id=pk)
#         serializer = EmployeeSerializer(snippet)
#         return Response(serializer.data)
#     else:
#         # return Response(status=status.HTTP_204_NO_CONTENT)
#         raise Http404