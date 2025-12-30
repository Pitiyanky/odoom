/** @odoo-module **/
import { registry } from "@web/core/registry";
import { Component } from "@odoo/owl";

class DoomAction extends Component {}
DoomAction.template = "odoom.DoomAction";

registry.category("actions").add("odoom.play", DoomAction);