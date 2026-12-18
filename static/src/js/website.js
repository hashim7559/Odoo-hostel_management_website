import { rpc } from "@web/core/network/rpc";
import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";
console.log(123456789)
export class RoomInteraction extends Interaction {
    static selector = ".demo-class";

    setup() {
        console.log("setup")
        this.rooms = [];
        this.inputValue = "hashim";
        this.el.querySelector(".badge").innerHTML=""
        this.el.querySelector(".rent").innerHTML=""
    }

    start() {
        console.log("start")
        this.demo()
        this.addListener(this.el.querySelector(".demo-op"), "change",() =>{
            this.demo()
        })
    }
    async demo(){

        const room = this.el.querySelector(".demo-op")
        console.log(room.value)
        const facility= this.el.querySelector(".badge");
        const rent = this.el.querySelector(".rent");
        let result = await rpc("/student_registration/rpc",{
            name: room.value
        });

        facility.innerHTML = ""
        facility.append(result["facilities"])

        rent.innerHTML = ""
        rent.append(result["rent"])
    }
}
registry.category("public.interactions").add("hostel_management_website.website", RoomInteraction)


