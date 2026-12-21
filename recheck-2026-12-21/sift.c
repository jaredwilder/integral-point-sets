#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef __int128 i128; typedef uint64_t u64; typedef int64_t i64;
/* sift: d1=|P0P1| d2=|P0P2| d12=|P1P2| ; X with r=|XP0|, r-k1=|XP1|, r-k2=|XP2| integers.
   A2 r^2 + 2H r + A0 = 0 must have an integer root, so H^2-A2*A0 is a square: sieve that. */
static const int P[3][7]={{9,5,17,19,23,29,31},{37,41,43,47,53,0,0},{59,61,67,71,73,0,0}};
static unsigned char Q[3][7][80]; static u64 M[3];
static inline u64 md(i64 x,u64 m){ i64 r=x%(i64)m; return r<0?r+m:r; }
int main(int c,char**v){ i64 d1=atoll(v[1]),d2=atoll(v[2]),d12=atoll(v[3]);
 i64 u=d1*d1+d2*d2-d12*d12; i128 K0=(i128)4*d1*d1*d2*d2-(i128)u*u; if(K0<=0||K0>>62){puts("bad base");return 1;} i64 K=(i64)K0;
 for(int g=0;g<3;g++){M[g]=1;for(int j=0;j<7;j++)if(P[g][j]){M[g]*=P[g][j];for(int x=0;x<P[g][j];x++)Q[g][j][x*x%P[g][j]]=1;}}
 static unsigned char S64[64]; for(int x=0;x<64;x++)S64[x*x%64]=1;
 i64 cells=0,out=0;
 #pragma omp parallel for schedule(dynamic,64) reduction(+:cells,out)
 for(i64 k1=-d1;k1<=d1;k1++){ i64 a=d1*d1-k1*k1,b=2*k1;
  for(i64 k2=-d2;k2<=d2;k2++){ cells++; i64 cc=d2*d2-k2*k2,e=2*k2; i64 C=2*d1*d1*cc-u*a, DD=2*d1*d1*e-u*b; i64 B=b*b-4*d1*d1;
   int ok=1; u64 H=(u64)K*(u64)a*(u64)b+(u64)C*(u64)DD, A2=(u64)K*(u64)B+(u64)DD*(u64)DD, A0=(u64)K*(u64)a*(u64)a+(u64)C*(u64)C;
   i128 T=(i128)K*B+(i128)DD*DD;
   if(T!=0){ if(!S64[(H*H-A2*A0)&63]) continue;
    for(int g=0;g<3&&ok;g++){ u64 m=M[g],k=md(K,m),aa=md(a,m),bb=md(b,m),c1=md(C,m),dd=md(DD,m),B1=md(B,m);
     u64 h=(k*aa%m*bb+c1*dd)%m, x2=(k*B1+dd*dd)%m, x0=(k*aa%m*aa+c1*c1)%m, q=(h*h%m+m-x2*x0%m)%m;
     for(int j=0;j<7;j++) if(P[g][j]&&!Q[g][j][q%P[g][j]]){ok=0;break;} } }
   if(ok){ out++;
    #pragma omp critical
    printf("%lld %lld\n",(long long)k1,(long long)k2);} } }
 fprintf(stderr,"cells %lld survivors %lld\n",(long long)cells,(long long)out); return 0; }
