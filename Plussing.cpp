#include<iostream>
using namespace std ;
int main () {
	int n;
	cout<<"enter odd number starting from 3  :";
	cin>>n;
	if (n%2!=00) {
		for (int i =1; i<=n;i++) {
			if (i == ((n+1)/2)) {
				for (int j = 1 ; j<= n;j++){
					cout<<"*";
				}
			}
			else {
				for (int j = 1 ; j<= n;j++){
						if (j == ((n+1)/2)) {
							cout<<"*";
						}
						else {
							cout<<" ";
						}
				}
			}
			cout<<endl;
		}
	}
	else {
				cout<<"please enter odd number strating from 3";
	}
	return 0;
}
