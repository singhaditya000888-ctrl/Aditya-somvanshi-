#include<iostream>
using namespace std;

int main() {


int a[100];
int n , pos , val , i; 
cout<<"enter the size of arrray element that you want to store:";
cin>>n;
for (int i = 0;i<=n-1;i++){
	cin>>a[i];
}	
cout<<"number of postion at which you want to insert the value :";
cin>>pos;
cout<<"value that you insert :";
cin>>val;
for (int i = n-1; i>=pos;i--){
	a[i+1] = a[i];
}
a[pos] = val;
n++;
for (int j=0;j<=n-1;j++){
	cout<<a[j]<<endl;
}


return 0 ;
}
