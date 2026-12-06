#include<iostream>
using namespace std ;
int fact(int p) {
	int facto =1;
	for (int i= 1;i<= p;i++) {
		facto = facto*i;
	}
	return facto;
}
int main ( ) {
	float ncr;
	int n,r;
	cout<<"enter n:";
	cin>>n;
	cout<<"enter r:";
	cin>>r;
	ncr = fact(n)/(fact(r)*fact(n-r));
	cout<<"value of ncr :"<<ncr;
	cout<<endl;
	return 0; 
}
