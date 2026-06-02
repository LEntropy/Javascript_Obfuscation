<?php
	session_start();

  $servername = "localhost";
  $username = "root";
  $password = "cucumber123";
  $dbname = "my_site";

    $get_id = $_POST['id'];
    $get_password = $_POST['pwd'];

// Create connection
$conn = mysqli_connect($servername, $username, $password, $dbname);

$sql = "SELECT * FROM member WHERE mem_id ='$get_id' and mem_passwd = '$get_password'";
$result = mysqli_query($conn, $sql);
$row = mysqli_fetch_assoc($result);

$db_id = $row["mem_id"];
$db_password = $row["mem_passwd"];

if ($get_id == $db_id && $get_password == $db_password) {
  $_SESSION['mem_id'] = $db_id;
      echo /*"Success<br>".
            "Ch_id : ".$get_eamil."<br>".
            "Ch_pwd : ".$get_password."<br>".
            "Db_id : ".$db_email."<br>".
            "Db_pwd : ".$db_password."<br>".*/
            "<script>location.href='index.html'</script>";
            
              die();
    } 
    else {
      echo "Failed<br>"/*.
      "Ch_id : ".$get_eamil."<br>".
      "Ch_pwd : ".$get_password."<br>".
      "Db_id : ".$db_email."<br>".
      "Db_pwd : ".$db_password."<br>"*/.
      "<a href='index.html'>메인으로</a>";
        die();
    }
    

?>