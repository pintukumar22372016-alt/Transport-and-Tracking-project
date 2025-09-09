#include<stdio.h> 
#include<conio.h> 
int main() 
{ 
   int maxsize=100; 
   int a[maxsize],i,size; 
   int count = 0; 
   printf("enter size of array\t"); 
   scanf("%d", &size); 
   printf("insert array elements\n"); 
 
   for(int i=0; i<size; i++) 
   { 
    printf("insert array element a[%d]\t", i); 
    scanf("%d", &a[i]); 
    count = count + 1; 
   }  
 
   printf("the array elements are\n"); 
 
   for(i=0; i<size; i++) 
   { 
    printf("array element a[%d] is \t %d \n", i,a[i]); 
     
   } 
   printf("after deleting an array element from beiginning the array elements are\n"); 
   if(count==0) 
   { 
    printf("underflow condition"); 
   } 
   else 
   { 
    for(i=0; i<size-1; i++) 
    { 
        a[i]=a[i+1]; 
    } 
    size = size-1; 
   } 
 
   for(i=0; i<size; i++) 
   { 
    printf("after deletion array element a[%d] is \t %d \n", i,a[i]); 
     
   } 
 
   return 0; 
} 
 