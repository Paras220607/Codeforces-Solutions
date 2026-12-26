#include <bits/stdc++.h>
using namespace std;


int main()
{
  int t;
  cin >> t;
  while(t--){
    int n;
    cin >> n;
    vector<int> arr(n);
    for (int i = 0; i < n;i++){
      cin >> arr[i];
    }
    sort(arr.begin(), arr.end());
    int x = arr[0];
    int count = 1,ans=0;

    for (int i = 1; i < n;i++){
      if(arr[i]==x+1 ){
        count++;
      }
      else if(arr[i]==x){
        x = arr[i];
        continue;
      }
      else{
        count = 1;
      }
      x = arr[i];
      ans = max(ans, count);
    }
    cout << max(ans,count) << endl;
  }

  return 0;
}

