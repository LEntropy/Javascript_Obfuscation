<?php
    session_start();

    $servername = "localhost";
    $username = "root";
    $password = "cucumber123";
    $dbname = "my_site";

	if(isset($_SESSION['mem_email'])==True){
		echo"<script>alert('you are already logined');
		location.href='index.html'
		</script>
		";
	}
?>
<!DOCTYPE HTML>
<!--
	Stellar by HTML5 UP
	html5up.net | @ajlkn
	Free for personal and commercial use under the CCA 3.0 license (html5up.net/license)
-->
<html>
	<head>
		<title>Generic - Stellar by HTML5 UP</title>
		<meta charset="utf-8" />
		<meta name="viewport" content="width=device-width, initial-scale=1, user-scalable=no" />
		<link rel="stylesheet" href="assets/css/main.css" />
		<noscript><link rel="stylesheet" href="assets/css/noscript.css" /></noscript>
	</head>
	<body class="is-preload">

		<!-- Wrapper -->
			<div id="wrapper">

				<!-- Header -->
					<header id="header">
						<h1>Regist</h1>
						<p>It might not work</p>
					</header>

				<!-- Main -->
					<div id="main">

						<!-- Content -->
							<section id="content" class="main">
							<form action="regsiter_end.php" method="post">
									<input type="text" name="name" placeholder="Name" required>
									<p><p>
									<input type="text" name="id" placeholder="ID" required>
									<p>
									<input type="password" name="pwd" placeholder="Password" required>
									<p>
									<input type="password" name="pwd2" placeholder="Confirm Password" required>
									<p><center>
									<input type="submit" value="Create Account" class="button primary"></center>
								</form>
							</section>

					</div>

				<!-- Footer -->
				<footer id="footer">
						<section>
							<h2>Information</h2>
							<dl class="alt">
								<dt>Address</dt>
								<dd>8, Baumoe-ro 20-gil, Seocho-gu, Seoul, Republic of Korea</dd>
								<dt>Phone</dt>
								<dd>(+850)02-381-4937</dd>
								<dt>Email</dt>
								<dd><a href="#">information@untitled.tld</a></dd>
							</dl>
							<ul class="icons">
								<li><a href="#" class="icon brands fa-twitter alt"><span class="label">Twitter</span></a></li>
								<li><a href="#" class="icon brands fa-facebook-f alt"><span class="label">Facebook</span></a></li>
								<li><a href="#" class="icon brands fa-instagram alt"><span class="label">Instagram</span></a></li>
								<li><a href="#" class="icon brands fa-github alt"><span class="label">GitHub</span></a></li>
								<li><a href="#" class="icon brands fa-dribbble alt"><span class="label">Dribbble</span></a></li>
							</ul>
						</section>
						<p class="copyright">&copy; Untitled. Design: <a href="https://html5up.net">HTML5 UP</a>.</p>
					</footer>

			</div>

		<!-- Scripts -->
			<script src="assets/js/jquery.min.js"></script>
			<script src="assets/js/jquery.scrollex.min.js"></script>
			<script src="assets/js/jquery.scrolly.min.js"></script>
			<script src="assets/js/browser.min.js"></script>
			<script src="assets/js/breakpoints.min.js"></script>
			<script src="assets/js/util.js"></script>
			<script src="assets/js/main.js"></script>

	</body>
</html>
<?php
    $conn->close();
?>