#include <bits/stdc++.h>
using namespace std;


int main()
{
int t;
cin>>t;
while(t--){
int a;
cin>>a;
int b;
cin>>b;
int x;
cin>>x;

int ans1;
if(a>b){
 ans1=a-b;
}
else if(b>a){
  ans1=b-a;
}
else{
  ans1=0;
}
 int ans2=INT_MAX;

   int c=0;
while(a!=0 || b!=0){

  if(a>b){
    a=a/x;
    c++;
  }
  else{
    b=b/x;
    c++;
  }
  int temp=abs(a-b)+c;
  if(temp<ans2){
    ans2=temp;
  }
}

if(ans1<=ans2){
  cout<<ans1<<endl;
}
else{
  cout<<ans2<<endl;
}
}



    return 0;
}