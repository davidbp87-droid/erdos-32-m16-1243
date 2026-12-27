#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static unsigned long long rngs; static unsigned rnd(){rngs^=rngs<<13;rngs^=rngs>>7;rngs^=rngs<<17;return rngs>>32;}
#define NMAX 3000
#define K 16
int isprime[NMAX+1]; int primes[500]; int np=0;
int covercnt[NMAX+1];
double wgt[NMAX+1];
double cost_of(){double c=0;for(int n=2;n<=NMAX;n++)if(!covercnt[n])c+=wgt[n];return c;}
int first_unc(){for(int n=2;n<=NMAX;n++)if(!covercnt[n])return n;return NMAX+1;}
int main(int argc,char**argv){
 long iters=atol(argv[1]); rngs=strtoull(argv[2],0,10)|1;
 for(int i=2;i<=NMAX;i++)isprime[i]=1;
 for(int i=2;i*i<=NMAX;i++)if(isprime[i])for(int j=i*i;j<=NMAX;j+=i)isprime[j]=0;
 for(int i=2;i<=NMAX;i++)if(isprime[i])primes[np++]=i;
 for(int n=2;n<=NMAX;n++)wgt[n]=exp(-(n-2)/250.0)+0.001;
 int a[K]; if(argc>3){for(int i=0;i<K;i++)a[i]=atoi(argv[3+i]);}else for(int i=0;i<K;i++)a[i]=rnd()%300;
 // dedup roughly
 for(int i=0;i<K;i++)for(int j=0;j<np;j++){int n=a[i]+primes[j];if(n<=NMAX)covercnt[n]++;}
 double cost=cost_of(); int bestfirst=first_unc(); int besta[K]; memcpy(besta,a,sizeof a);
 printf("start cost %.3f first %d\n",cost,bestfirst);fflush(stdout);
 for(long it=0;it<iters;it++){
  double frac=(double)it/iters; double T=0.05*(1-frac)+0.0005;
  int idx=rnd()%K; int old=a[idx]; int nw;
  if(rnd()%3) nw=old+(int)(rnd()%41)-20; else nw=rnd()%600;
  if(nw<0||nw>1500||nw==old)continue;
  int dup=0;for(int i=0;i<K;i++)if(i!=idx&&a[i]==nw)dup=1; if(dup)continue;
  double delta=0;
  for(int j=0;j<np;j++){int n=old+primes[j];if(n<=NMAX&&covercnt[n]==1)delta+=wgt[n];}
  // apply removal temporarily for add delta
  for(int j=0;j<np;j++){int n=old+primes[j];if(n<=NMAX)covercnt[n]--;}
  for(int j=0;j<np;j++){int n=nw+primes[j];if(n<=NMAX&&covercnt[n]==0)delta-=wgt[n];}
  if(delta<=0||(rnd()%1000000)/1e6<exp(-delta/T)){
   for(int j=0;j<np;j++){int n=nw+primes[j];if(n<=NMAX)covercnt[n]++;}
   a[idx]=nw;cost+=delta;
   int fu=first_unc();
   if(fu>bestfirst){bestfirst=fu;memcpy(besta,a,sizeof a);printf("it %ld first_unc %d shifts:",it,fu);for(int i=0;i<K;i++)printf(" %d",a[i]);printf("\n");fflush(stdout);}
  }else{
   for(int j=0;j<np;j++){int n=old+primes[j];if(n<=NMAX)covercnt[n]++;}
  }
 }
 printf("best first_unc %d shifts:",bestfirst);for(int i=0;i<K;i++)printf(" %d",besta[i]);printf("\n");return 0;
}
