/* DRONE MASTER 공유 저장소(Firebase) 설정
   Firebase 콘솔 → 프로젝트 설정 → 내 앱(웹) → "SDK 설정 및 구성"의 firebaseConfig 값을 아래 null 자리에 붙여 넣는다.
   이 값은 공개되어도 되는 주소록 같은 것이다(비밀번호 아님). 실제 잠금은 firestore.rules 의 허가 명단이 한다.
   null 이면 공유 저장소 없이 이 브라우저에만 저장한다. */
window.DRONE_FIREBASE = null;
