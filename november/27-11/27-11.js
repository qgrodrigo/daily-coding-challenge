function calculateAge(birthday) {

    let birthdaySplit = birthday.split('-');
    let actuallyDate = new Date(2025, 11, 27);
    let birthDate = new Date(birthdaySplit[0], birthdaySplit[1], birthdaySplit[2]);

    let age = actuallyDate.getFullYear() - birthDate.getFullYear();

    console.log(age);

    return age;
}

//Tests:
calculateAge("2000-11-20") //should return 25.
calculateAge("2000-12-01") //should return 24.
calculateAge("2014-10-25") //should return 11.
calculateAge("1994-01-06") //should return 31.
calculateAge("1994-12-14") //should return 30.