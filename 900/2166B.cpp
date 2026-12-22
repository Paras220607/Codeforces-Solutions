#include <bits/stdc++.h>
using namespace std;


int main()
{
  int t;
  cin >> t;
  while(t--){
    int max, b, n;
    cin >> max >> b >> n;
    float min = max / n;
    if(b>min and b<max){
      cout << "2" << endl;
    }
    else{
      cout << "1" << endl;
    }

  }

  return 0;
}