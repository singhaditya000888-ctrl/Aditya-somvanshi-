#include<iostream>
using namespace std;

int main() {


int a[100];
int n , pos  , i; 
cout<<"enter the size of arrray element that you want to store:";
cin>>n;
for (int i = 0;i<=n-1;i++){
	cin>>a[i];
}	
cout<<"number of postion thta you want to eleminate :";
cin>>pos;

for (int i = pos; i<=n-2;i++){
	a[i] = a[i+1];
}
n--;
for (int j=0;j<=n-1;j++){
	cout<<a[j]<<endl;
}


return 0 ;
}
