package main
import ("fmt";"os";"os/exec")
func main(){
  bin:="/home/b4n1/B4N1-Frameworks/private-repos/b4n1-enc/target/release/b4n1-enc"
  tmp,err:=os.MkdirTemp("","ex-"); if err!=nil{fmt.Fprintln(os.Stderr,err);os.Exit(1)}
  defer os.RemoveAll(tmp)
  in:=tmp+"/secret.txt"; os.WriteFile(in,[]byte("hello secret"),0644)
  enc:=tmp+"/secret.txt.b4n1enc"
  os.Setenv("B4N1_ENC_PASSPHRASE","testpassphrase123")
  if out,e:=exec.Command(bin,"seal",in,enc).CombinedOutput(); e!=nil{fmt.Fprintln(os.Stderr,e,string(out));os.Exit(1)}
  // wrong pass
  os.Setenv("B4N1_ENC_PASSPHRASE","wrongpassphrase1")
  _,err=exec.Command(bin,"open",enc).CombinedOutput()
  if err==nil{fmt.Fprintln(os.Stderr,"expected non-zero");os.Exit(1)}
  fmt.Println("exit (expect !=0):", err)
  fmt.Println("OK")
}
func min(a,b int)int{if a<b{return a};return b}
