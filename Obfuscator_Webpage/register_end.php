<?php
    $name = $_POST['name'];
    $id = $_POST['id'];
    $pswd = $_POST['pwd'];

    $servername = "localhost";
    $username = "root";
    $password = "cucumber123";
    $dbname = "my_site";

// Create connection
    $conn = new mysqli($servername, $username, $password, $dbname);
    //$stmt = $conn->prepare("INSERT INTO mem_inf (name1, pswd, email) VALUES (?, ?, ?)");

// Check connection
    if ($conn->connect_error) {
    die("Connection failed: " . $conn->connect_error);
    }

    if(isset($_SESSION['mem_id'])==FALSE){
        $sql = "INSERT INTO member (mem_name, mem_id, mem_passwd) VALUES ('$name','$id', '$pswd') ";
    }

    //$stmt->execute();

    $result = mysqli_query($conn,$sql);
    if ($result=== false){
        echo'save failed';
        error_log(mysqli_error($conn));
    }
    else{
       //echo "정상적으로 회원가입에 성공하였습니다.<br>"."id : $id"."<br>"."pwd : $pswd"."<br>".
            //"<a href='index.php'>메인으로</a>";
            echo "<script>alert('Register Success!');
                location.href='login.php';</script>";
    }

    $conn->close();
?>