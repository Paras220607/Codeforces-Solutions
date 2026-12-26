#include <bits/stdc++.h>
using namespace std;

int main()
{
    int t;
    cin >> t;

    while (t--)
    {
        int n;
        cin >> n;

        vector<int> a(n);

        for (int i = 0; i < n; i++)
        cin >> a[i];

        int h = a.size() - 1, l = 0;

            while (h > l)
            {
                if (a[h] == 0)
                {
                    h--;
                }
                else if (a[l] == 0)
                {
                    l++;
                }
                else if (a[h] != 0 and a[l] != 0)
                {
                    if (a[h] != 1)
                    {
                        a[h] = 1;
                    }
                    if (a[l] != 1)
                    {
                        a[l] = 1;
                    }
                    break;
                }
            }
            if(h==l and a[l]!=0){
                a[l] = 1;
            }
        
        for (int i = 0; i < a.size();i++){
            if(a[i]==-1){
                a[i] = 0;
            }
            cout << a[i] << " ";
        
    }
        cout << endl;
    }

    return 0;
}