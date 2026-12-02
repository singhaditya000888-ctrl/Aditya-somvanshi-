#include<iostream>
using namespace std;

int main() {
    int n, m;
    cout << "enter the array size " << endl;
    cin >> n >> m;
    int ab[n][m];
    
    
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            cin >> ab[i][j];
        }
    }
    
    for (int i = 0; i < n; i++) {
        cout<<"[\t";
        for (int j = 0; j < m; j++) {
            cout <<ab[i][j] << "\t"; 
        }
        cout << "]" <<endl; 
    }
    
    return 0;
}
