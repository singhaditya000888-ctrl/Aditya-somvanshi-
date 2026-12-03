#include<iostream>
using namespace std ;
int main () {
	int row = 5;
	for (int i=1; i<= row;i++) {
		for(int j = 1 ; j<=row-i;j++){
			cout<<" ";
		}
		for(int k= 1; k<= (2*i-1); k++){
			cout<<"*";
		}
		cout<<endl;
	}
	int bow = 4;
	for (int l=1; l<= bow;l++) {
		for(int m= 1 ; m<=l; m++){
			cout<<" ";
		}
		for(int n= 1; n<=(9-2*l ); n++){
			cout<<"*";
		}
		cout<<endl;
	}
	
return 0;
}
