#include<iostream>
using namespace std ;
int main () {
 int m ;
 cout<<"enter the number ";
 cin>>m;
 for (int i=1; i<= m;i++) {
 			if (i == 1 || i== m) {
 				for (int j = 1;j<= m;j++) {
 					cout<<"*";
 				}
 			}
 			else {
 				for (int j = 1;j<= m;j++) {
 					if (j== 1|| j==m){
 						cout<<"*";
 					}
 					else {
 						cout<<" ";
 					}
 				}
 			}
 			cout<<endl;
 }
 
 return 0;
}
