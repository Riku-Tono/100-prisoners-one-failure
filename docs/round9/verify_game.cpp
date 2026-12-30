// Exhaustive end-to-end audit of the 10-prisoner strategy. C++17, no libraries.
// Labels 0..8 are the alphabet. Label 9 is the common anchor.
#include <algorithm>
#include <array>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
using namespace std;
int main(int argc, char **argv) {
    static int jump[100000];
    fill_n(jump,100000,-1);
    const string path=argc>1 ? argv[1] : "words_588.txt";
    ifstream input(path);
    if(!input) throw runtime_error("missing "+path);
    int rules=0;
    string w;
    while(input >> w) {
        if(w.size()!=5) throw runtime_error("bad length");
        array<int,6> cycle{9};
        bool used[9]={};
        for(int i=0;i<5;++i) {
            int x=w[i]-'0';
            if(x<0 || x>=9 || used[x]) throw runtime_error("bad symbol");
            used[x]=true;
            cycle[i+1]=x;
        }
        // On a target cycle, skip the fifth vertex after the start only
        // if it is not the anchor. The key is the start plus 4 observations.
        for(int i=0;i<6;++i){
            int target=cycle[(i+5)%6];
            if(target==9) continue;
            int key=0;
            for(int j=0;j<5;++j) key=10*key+cycle[(i+j)%6];
            if(jump[key]!=-1) throw runtime_error("conflicting history");
            jump[key]=target;
            ++rules;
        }
    }
    array<int,10> boxes;
    iota(boxes.begin(),boxes.end(),0);
    int trials=0, both=0, lost=0, gained=0, neither=0;
    do {
        int cf=0,modified=0;
        for(int start=0;start<10;++start){
            int next=start, key=start;
            for(int step=0;step<4;++step){
                next=boxes[next];
                key=key*10+next;
                if(next==start) break;
            }
            if(next==start){++cf; ++modified; continue;}
            cf+=boxes[next]==start;
            int last=(jump[key]<0 ? next : jump[key]);
            modified+=boxes[last]==start;
        }
        if(cf>=9) (modified>=9 ? both : lost)++;
        else (modified>=9 ? gained : neither)++;
        ++trials;
    } while(next_permutation(boxes.begin(),boxes.end()));
    cout<<path<<" rules="<<rules<<" placements="<<trials<<" CF="<<both+lost
        <<" modified="<<both+gained<<" gained="<<gained<<" lost="<<lost
        <<" neither="<<neither<<'\n';
    if(rules!=2940 || trials!=3628800 || both!=1285920 || lost || gained!=14112)
        throw runtime_error("count mismatch");
}
