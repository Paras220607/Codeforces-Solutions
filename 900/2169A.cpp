#include <bits/stdc++.h>
using namespace std;


int main()
{
int t;
cin>>t;
while(t--){
  int n,a;
  cin>>n>>a;
  int arr[n];
  int l=0,r=0;
  for(int i=0;i<n;i++){
    cin>>arr[i];
    if(arr[i]<a){
      l++; 
    }
    else if(arr[i]>a){
      r++;
    }
  }
  if(l>r){
    cout<<a-1<<endl;
  }
  else {
    cout<<a+1<<endl;
  }
}

    return 0;
}