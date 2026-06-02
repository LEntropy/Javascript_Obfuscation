function calculate(x, y) {
    var sum = 0;
    for (var i = 0; i < y; i++) {
        if (i % 2 === 0) {
            sum += x;
        } else {
            sum -= x;
        }
    }
    return sum;
}

var result = calculate(5, 7);
console.log("Result:", result);
var isValidURL = new RegExp("^(https?|ftp)://[\\w\\-]+(\\.[\\w\\-]+)+([\\w\\-.,@?^=%&:/~+#]*[\\w\\-@?^=%&/~+#])?$");
var urlCheck = new RegExp('(?:https?|ftp)');
var isValidLDAP = new RegExp("^(ldap://)");
var ldapCheck = new RegExp('(?:ldap)');
