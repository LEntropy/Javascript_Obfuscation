<?php
// 다운로드할 파일 이름
$data = $_GET['dat'];
$filename = "obfuscated.js";

// 다운로드할 내용
$content = $data;

// 헤더 설정
header("Content-Disposition: attachment; filename=\"$filename\"");
header("Content-Type: application/javascript");

// 파일 내용 출력
echo $content;
?>